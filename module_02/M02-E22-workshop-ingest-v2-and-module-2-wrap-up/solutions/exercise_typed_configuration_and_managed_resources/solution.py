"""Typed configuration and managed resources: ingest v2 (solution).

The Settings singleton and its getters become one frozen AppConfig loaded in
main(), the composition root; the files are written by context-managed atomic
sinks; dry-run and strict mode are choices of collaborators, not flags. One
deliberate behavior change, in its own step: main() catches only IngestError
and ConfigError (exit code 2); any other exception is a bug and propagates.
"""

import argparse
import copy
import json
import math
import os
import sys
import tempfile
import tomllib
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from contextlib import suppress
from dataclasses import dataclass
from decimal import MAX_PREC, ROUND_HALF_UP, Decimal, InvalidOperation, localcontext
from pathlib import Path
from types import TracebackType
from typing import IO, Any, Self

# ---------------------------------------------------------------- domain


class IngestError(Exception):
    """Root of every ingest failure."""


class SourceError(IngestError):
    """The whole source is unusable."""

    def __init__(self, source: str, reason: str) -> None:
        super().__init__(f"source {source!r}: {reason}")
        self.source = source
        self.reason = reason


class RecordError(IngestError):
    """One record is invalid: set it aside and continue."""

    def __init__(self, line: int, reason: str) -> None:
        super().__init__(f"line {line}: {reason}")
        self.line = line
        self.reason = reason


CENT = Decimal("0.01")


def to_cent(amount: Decimal) -> Decimal:
    """Half-up to the cent, where the legacy rounded: the minimum and the output."""
    if amount.is_infinite():
        return amount
    with localcontext(prec=MAX_PREC):            # 1e30 has 33 digits at the cent
        return amount.quantize(CENT, ROUND_HALF_UP)


@dataclass(frozen=True, slots=True, kw_only=True)
class OrderRecord:
    """A local copy of the frozen OrderRecord: Decimal amount, valid currency."""

    order_id: str
    customer_id: str
    amount: Decimal
    currency: str

    def __post_init__(self) -> None:
        if self.amount <= 0:
            raise ValueError(f"amount must be > 0, got {self.amount}")
        object.__setattr__(self, "currency", self.currency.strip().upper())

    def in_eur(self, rates: Mapping[str, Decimal]) -> OrderRecord:
        rate = rates[self.currency]
        if math.isinf(float(self.amount) * float(rate)):   # inf, 1e400: the legacy's
            amount = Decimal("Infinity")                    # float was infinite too
        else:
            with localcontext(prec=MAX_PREC):     # exact: 0.001 stays positive
                amount = self.amount * rate
        return copy.replace(self, amount=amount, currency="EUR")


RATES: Mapping[str, Decimal] = {"EUR": Decimal("1.0"), "USD": Decimal("0.9"),
                                "GBP": Decimal("1.15")}
Row = dict[str, str]


def load_source(path: Path, *, encoding: str) -> str:
    try:
        return path.read_text(encoding=encoding)
    except OSError as error:
        raise SourceError(str(path), "cannot be read") from error


def read_order_rows(text: str, *, source: str) -> Iterator[tuple[int, str, Row]]:
    lines = text.splitlines()
    if not lines:
        raise SourceError(source, "no header line")
    header = [name.strip() for name in lines[0].split(",")]
    for number, line in enumerate(lines[1:], start=2):
        if line.strip():
            values = [value.strip() for value in line.split(",")]
            yield number, line, dict(zip(header, values, strict=False))


def parse_decimal(text: str) -> Decimal | None:
    try:
        value = Decimal(text)
    except InvalidOperation:
        return None
    return None if value.is_nan() else value       # inf stays a number, as before


class RecordValidator:
    """The legacy rules, in the legacy order, as one component."""

    def __init__(self, *, rates: Mapping[str, Decimal], min_amount: Decimal) -> None:
        self._rates = dict(rates)
        self._min_amount = min_amount

    def validate(self, line: int, row: Row) -> OrderRecord | None:
        if not row.get("order_id"):
            raise RecordError(line, "missing order_id")
        amount = parse_decimal(row.get("amount", ""))
        if amount is None:
            raise RecordError(line, "invalid amount")
        if amount <= 0:
            raise RecordError(line, "amount must be positive")
        currency = row.get("currency", "")
        if currency.upper() not in self._rates:
            raise RecordError(line, f"unknown currency {currency}")
        record = OrderRecord(order_id=row["order_id"],
                             customer_id=row.get("customer_id", ""),
                             amount=amount, currency=currency).in_eur(self._rates)
        if to_cent(record.amount) < self._min_amount:   # the legacy compared the
            return None                                 # rounded total
        if "customer_id" not in row:             # the legacy failed the whole run here
            raise IngestError(f"line {line}: no customer_id column")
        return record


@dataclass(frozen=True, slots=True)
class QuarantinedRecord:
    line: int
    raw: str
    error: RecordError


class Quarantine:
    """The quarantine: refused records, with the reason."""

    def __init__(self) -> None:
        self._items: list[QuarantinedRecord] = []

    def add(self, line: int, raw: str, error: RecordError) -> None:
        self._items.append(QuarantinedRecord(line, raw, error))

    @property
    def items(self) -> tuple[QuarantinedRecord, ...]:
        return tuple(self._items)


class StrictQuarantine:
    """Strict mode as a collaborator: the first refused record stops the run."""

    def add(self, line: int, raw: str, error: RecordError) -> None:
        raise error

    @property
    def items(self) -> tuple[QuarantinedRecord, ...]:
        return ()


def to_row(record: OrderRecord) -> Row:
    cents = to_cent(record.amount)
    amount = "inf" if cents.is_infinite() else str(cents)     # the legacy's text
    return {"order_id": record.order_id, "customer_id": record.customer_id,
            "amount_eur": amount}


# ---------------------------------------------------------------- sinks

Encoder = Callable[[list[Row]], bytes]


def encode_json_lines(rows: list[Row]) -> bytes:
    return "".join(json.dumps(row) + "\n" for row in rows).encode()


def encode_rejects(rows: list[Row]) -> bytes:
    return "".join(row["error"] + "\n" for row in rows).encode()


class AtomicFileSink:
    """The atomic sink: a temporary file that os.replace() publishes on success."""

    def __init__(self, path: Path, encoder: Encoder) -> None:
        self._path = path
        self._encoder = encoder
        self._file: IO[bytes] | None = None

    def __enter__(self) -> Self:
        if self._file is not None:
            raise ValueError("the sink is already open")
        self._file = tempfile.NamedTemporaryFile(
            dir=self._path.parent, prefix=f".{self._path.name}.", suffix=".tmp",
            delete=False)
        return self

    def write_many(self, rows: list[Row]) -> None:
        if self._file is None:
            raise ValueError("write_many() is only allowed inside the with block")
        self._file.write(self._encoder(rows))

    def __exit__(self, exc_type: type[BaseException] | None,
                 exc: BaseException | None, tb: TracebackType | None) -> None:
        if self._file is None:
            return
        file, self._file = self._file, None
        temp = Path(file.name)
        replaced = False
        try:
            self._close(file, exc)
            if exc_type is None:
                os.replace(temp, self._path)
                replaced = True
        finally:
            if not replaced:
                with suppress(OSError):
                    temp.unlink()

    @staticmethod
    def _close(file: IO[bytes], exc: BaseException | None) -> None:
        try:
            file.close()
        except OSError as error:
            if exc is None:
                raise
            exc.add_note(f"closing the temporary file also failed: {error}")


# [start:discard]
class DiscardSink:
    """The dry-run sink: same interface, writes nothing (replaces the dry_run flag)."""

    def __enter__(self) -> Self:
        return self

    def write_many(self, rows: list[Row]) -> None:
        pass

    def __exit__(self, exc_type: type[BaseException] | None,
                 exc: BaseException | None, tb: TracebackType | None) -> None:
        return None
# [end:discard]


class JsonLinesSink:
    """An in-memory sink, handy in tests."""

    def __init__(self) -> None:
        self._parts: list[str] = []

    def write_many(self, rows: list[Row]) -> None:
        self._parts.append(encode_json_lines(rows).decode())

    def getvalue(self) -> str:
        return "".join(self._parts)


ManagedSink = AtomicFileSink | DiscardSink           # used in a with block
Sink = ManagedSink | JsonLinesSink                   # a Protocol in a later module


@dataclass(frozen=True, slots=True)
class RunSummary:
    written: int
    rejected: int

    def line(self) -> str:
        return f"{self.written} written, {self.rejected} rejected"

    @property
    def exit_code(self) -> int:
        return 1 if self.rejected else 0


class IngestPipeline:
    """Composes the parts; it parses, validates and writes nothing itself."""

    def __init__(self, *, validator: RecordValidator, sink: Sink,
                 quarantine: Quarantine | StrictQuarantine) -> None:
        self._validator = validator
        self._sink = sink
        self._quarantine = quarantine

    def run(self, rows: Iterable[tuple[int, str, Row]]) -> RunSummary:
        accepted: list[OrderRecord] = []
        for line, raw, row in rows:
            try:
                record = self._validator.validate(line, row)
            except RecordError as error:
                self._quarantine.add(line, raw, error)
                continue
            if record is not None:
                accepted.append(record)
        self._sink.write_many([to_row(record) for record in accepted])
        return RunSummary(written=len(accepted),
                          rejected=len(self._quarantine.items))


# ---------------------------------------------------------------- configuration

# [start:config]
@dataclass(frozen=True, slots=True, kw_only=True)
class SourceConfig:
    path: Path
    encoding: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ExportConfig:
    output: Path
    rejects: Path
    min_amount: Decimal
    dry_run: bool


@dataclass(frozen=True, slots=True, kw_only=True)
class AppConfig:
    source: SourceConfig
    export: ExportConfig
# [end:config]


class ConfigError(ValueError):
    """Invalid configuration; `problems` lists everything that was found."""

    def __init__(self, *problems: str) -> None:
        super().__init__("; ".join(problems))
        self.problems = problems


Layer = dict[str, dict[str, Any]]

# [start:tables]
DEFAULTS: Layer = {                              # the lowest layer: no field defaults
    "source": {"encoding": "utf-8"},             # source.path has none: required
    "export": {"output": "orders.jsonl", "rejects": "rejects.txt",
               "min_amount": Decimal("0"), "dry_run": False},
}
FILE_FIELDS: dict[str, dict[str, type]] = {
    "source": {"path": str, "encoding": str},
    "export": {"output": str, "rejects": str, "min_amount": Decimal, "dry_run": bool},
}
# [end:tables]


def parse_bool(text: str) -> bool:
    """The boolean converter: "true", "yes", "1" or "on", and their opposites."""
    match text.strip().lower():
        case "1" | "true" | "yes" | "on":
            return True
        case "0" | "false" | "no" | "off":
            return False
    raise ValueError(f"not a boolean: {text!r}")


# [start:minimum]
def parse_minimum(text: str) -> Decimal:
    """Decimal(text); NaN is refused here instead of failing later."""
    try:
        value = Decimal(text)
    except InvalidOperation:
        raise ValueError(f"not a number: {text!r}") from None
    if value.is_nan():                           # Decimal("NaN") >= x would raise
        raise ValueError(f"not a number: {text!r}")
    return value                                 # negative or infinite: allowed
# [end:minimum]


# [start:env_table]
PREFIX = "INGEST_"
ENV_VARS: dict[str, tuple[str, str, Callable[[str], Any]]] = {
    "INGEST_SOURCE_PATH": ("source", "path", str),
    "INGEST_ENCODING": ("source", "encoding", str),
    "INGEST_OUTPUT": ("export", "output", str),             # legacy name, same meaning
    "INGEST_REJECTS": ("export", "rejects", str),           # legacy name, same meaning
    "INGEST_MIN_AMOUNT": ("export", "min_amount", parse_minimum),   # legacy name
    "INGEST_DRY_RUN": ("export", "dry_run", parse_bool),
}
# [end:env_table]


def read_environment(environ: Mapping[str, str], problems: list[str]) -> Layer:
    """The rule: known INGEST_ variables converted, unknown ones reported."""
    layer: Layer = {}
    for name, text in environ.items():
        if not name.startswith(PREFIX):
            continue                             # not ours: ignored
        if name not in ENV_VARS:
            problems.append(f"environment {name}: unknown variable")
            continue
        section, key, convert = ENV_VARS[name]
        try:
            layer.setdefault(section, {})[key] = convert(text)
        except ValueError as error:
            problems.append(f"environment {name}: {error}")
    return layer


# [start:read_file]
def read_file(toml_text: str, problems: list[str]) -> Layer:
    try:
        data = tomllib.loads(toml_text, parse_float=Decimal)   # 5.10 stays exact
    except tomllib.TOMLDecodeError as error:   # nothing parsed: nothing else to check
        raise ConfigError(f"config file line {error.lineno}: {error.msg}") from error
    layer: Layer = {}
    for section, values in data.items():
        if section not in FILE_FIELDS or not isinstance(values, dict):
            problems.append(f"config file [{section}]: unknown section")
            continue
        for key, value in values.items():
            where = f"config file {section}.{key}"
            expected = FILE_FIELDS[section].get(key)
            if expected is None:
                problems.append(f"{where}: unknown key")
            elif expected is Decimal:
                if isinstance(value, bool) or not isinstance(value, int | Decimal):
                    problems.append(f"{where}: expected a number")
                elif Decimal(value).is_nan():
                    problems.append(f"{where}: not a number")
                else:
                    layer.setdefault(section, {})[key] = Decimal(value)
            elif not isinstance(value, expected):
                problems.append(f"{where}: expected {expected.__name__}")
            else:
                layer.setdefault(section, {})[key] = value
    return layer
# [end:read_file]


def merge(*layers: Layer) -> Layer:
    """Key by key, lowest priority first: a layer overrides only what it supplies."""
    merged: Layer = {}
    for layer in layers:
        for section, values in layer.items():
            merged.setdefault(section, {}).update(values)
    return merged


# [start:load]
def load_app_config(toml_text: str, environ: Mapping[str, str], *,
                    folder: Path) -> AppConfig:
    """Defaults < TOML < environment, key by key; every problem in one ConfigError."""
    problems: list[str] = []
    file_layer = read_file(toml_text, problems)
    merged = merge(DEFAULTS, file_layer, read_environment(environ, problems))
    if "path" not in merged["source"]:
        problems.append("source.path is required (config file or INGEST_SOURCE_PATH)")
    if problems:
        raise ConfigError(*problems)
    source, export = merged["source"], merged["export"]
    return AppConfig(                            # relative paths: inside `folder`
        source=SourceConfig(path=folder / source["path"], encoding=source["encoding"]),
        export=ExportConfig(output=folder / export["output"],
                            rejects=folder / export["rejects"],
                            min_amount=export["min_amount"], dry_run=export["dry_run"]))
# [end:load]


# ---------------------------------------------------------------- composition root

# [start:compose]
def choose_sinks(export: ExportConfig) -> tuple[ManagedSink, ManagedSink]:
    """Dry-run is a choice of collaborators made once, here, not a flag passed down."""
    if export.dry_run:
        return DiscardSink(), DiscardSink()
    return (AtomicFileSink(export.output, encode_json_lines),
            AtomicFileSink(export.rejects, encode_rejects))


def run_import(config: AppConfig, *, rates: Mapping[str, Decimal],
               quarantine: Quarantine | StrictQuarantine) -> RunSummary:
    validator = RecordValidator(rates=rates, min_amount=config.export.min_amount)
    orders, rejects = choose_sinks(config.export)
    with orders, rejects:                        # a failure inside: neither file
        text = load_source(config.source.path, encoding=config.source.encoding)
        rows = read_order_rows(text, source=str(config.source.path))
        summary = IngestPipeline(validator=validator, sink=orders,
                                 quarantine=quarantine).run(rows)
        rejects.write_many([{"error": str(item.error)} for item in quarantine.items])
    return summary
# [end:compose]


def parse_cli(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="ingest")
    parser.add_argument("--config", default=None, help="TOML configuration file")
    parser.add_argument("--strict", action="store_true",
                        help="fail the run at the first invalid record")
    return parser.parse_args(list(argv))


def read_config_text(path: str | None, read_text: Callable[[str], str]) -> str:
    if path is None:
        return ""                                # environment and defaults only
    try:
        return read_text(path)
    except OSError as error:
        raise ConfigError(f"config file {path}: cannot be read") from error


# [start:main]
def main(argv: Sequence[str], environ: Mapping[str, str], *,
         read_text: Callable[[str], str], folder: Path,
         rates: Mapping[str, Decimal] = RATES) -> int:
    """The composition root: load the configuration once, build, run, report."""
    options = parse_cli(argv)
    quarantine = StrictQuarantine() if options.strict else Quarantine()
    try:
        config = load_app_config(read_config_text(options.config, read_text),
                                 environ, folder=folder)
        summary = run_import(config, rates=rates, quarantine=quarantine)
    except (IngestError, ConfigError):           # expected failures only
        print("import failed")
        return 2
    print(summary.line())                        # a bug (TypeError...) propagates
    return summary.exit_code
# [end:main]


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:], os.environ,
                  read_text=lambda path: Path(path).read_text(encoding="utf-8"),
                  folder=Path.cwd()))
