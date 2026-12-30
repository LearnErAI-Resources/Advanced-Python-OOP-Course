"""Typed configuration and managed resources: ingest v2 (STARTER).

This file is the previous exercise's reference solution. The components are clean, but the
importer still reads a Settings singleton through getters, opens its files in
IngestManager.__init__, takes a dry_run flag and turns every exception into
exit code 2. Finish ingest v2:

- One configuration shape, frozen, slotted, keyword-only, no field defaults:
  SourceConfig(path: Path, encoding: str); ExportConfig(output: Path,
  rejects: Path, min_amount: Decimal, dry_run: bool); AppConfig(source, export).
- ConfigError(ValueError) built as ConfigError(*problems), with `problems`.
- load_app_config(toml_text, environ, *, folder) -> AppConfig:
  - defaults < TOML < environment, key by key; the defaults are a DEFAULTS
    layer (encoding "utf-8", output "orders.jsonl", rejects "rejects.txt",
    min_amount 0, dry_run false); source.path is required;
  - TOML is read with tomllib.loads(text, parse_float=Decimal); an int is
    accepted for min_amount, a bool never; a NaN value is a problem;
  - ENV_VARS: INGEST_SOURCE_PATH, INGEST_ENCODING, INGEST_OUTPUT,
    INGEST_REJECTS, INGEST_MIN_AMOUNT (Decimal(text), not NaN; negative
    or infinite allowed), INGEST_DRY_RUN; other INGEST_ variables are problems
    ("environment <NAME>: unknown variable"), the rest is ignored;
  - other messages as in the configuration exercise: "config file <section>.<key>: unknown
    key" and "source.path is required (config file or INGEST_SOURCE_PATH)";
  - relative paths are resolved against `folder`; problems are collected
    and raised together, except a TOML syntax error (alone, chained).
- AtomicFileSink(path, encoder) for the orders and the rejects,
  in one `with` block: both files appear only when the run succeeds.
  DiscardSink replaces the dry_run flag: the composition root chooses it.
- main(argv, environ, *, read_text, folder, rates=RATES) -> int: options
  --config PATH and --strict; prints the legacy summary line or
  "import failed"; exit codes 0, 1, 2 as before.
- Deliberate change 2, in its own step once the rest is green: main() catches
  only IngestError and ConfigError (code 2); any other exception propagates.
- Settings and IngestManager disappear.
"""


import copy
import json
import math
import os
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass
from decimal import MAX_PREC, ROUND_HALF_UP, Decimal, InvalidOperation, localcontext
from typing import ClassVar


# [start:errors]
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
# [end:errors]


# [start:record]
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
        """The conversion lives with the data it uses (was IngestManager._total)."""
        rate = rates[self.currency]
        if math.isinf(float(self.amount) * float(rate)):   # inf, 1e400: the legacy's
            amount = Decimal("Infinity")                    # float was infinite too
        else:
            with localcontext(prec=MAX_PREC):     # exact: 0.001 stays positive
                amount = self.amount * rate
        return copy.replace(self, amount=amount, currency="EUR")
# [end:record]


RATES: Mapping[str, Decimal] = {"EUR": Decimal("1.0"), "USD": Decimal("0.9"),
                                "GBP": Decimal("1.15")}
Row = dict[str, str]


# [start:reader]
def load_source(path: str, *, encoding: str = "utf-8") -> str:
    """Read the whole source; the infrastructure error becomes a domain error."""
    try:
        with open(path, encoding=encoding) as source:
            return source.read()
    except OSError as error:
        raise SourceError(path, "cannot be read") from error


def read_order_rows(text: str, *, source: str) -> Iterator[tuple[int, str, Row]]:
    """CSV rows with their line number and raw text; blank lines are skipped."""
    lines = text.splitlines()
    if not lines:
        raise SourceError(source, "no header line")
    header = [name.strip() for name in lines[0].split(",")]
    for number, line in enumerate(lines[1:], start=2):
        if line.strip():
            values = [value.strip() for value in line.split(",")]
            yield number, line, dict(zip(header, values, strict=False))
# [end:reader]


# [start:validator]
class RecordValidator:
    """The legacy rules, in the legacy order, as one component."""

    def __init__(self, *, rates: Mapping[str, Decimal], min_amount: Decimal) -> None:
        self._rates = dict(rates)
        self._min_amount = min_amount

    def validate(self, line: int, row: Row) -> OrderRecord | None:
        """The record in EUR, None when below the minimum, RecordError if invalid."""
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


def parse_decimal(text: str) -> Decimal | None:
    """A Decimal, or None; NaN too, which the legacy's float() skipped silently."""
    try:
        value = Decimal(text)
    except InvalidOperation:
        return None
    return None if value.is_nan() else value       # inf stays a number, as before
# [end:validator]


# [start:sink]
class JsonLinesSink:
    """Collects rows as JSON Lines in memory (write_many/getvalue)."""

    def __init__(self) -> None:
        self._parts: list[str] = []

    def write_many(self, rows: Iterable[dict[str, str]]) -> None:
        self._parts.extend(json.dumps(row) + "\n" for row in rows)

    def getvalue(self) -> str:
        return "".join(self._parts)


def to_row(record: OrderRecord) -> dict[str, str]:
    cents = to_cent(record.amount)
    amount = "inf" if cents.is_infinite() else str(cents)     # the legacy's text
    return {"order_id": record.order_id, "customer_id": record.customer_id,
            "amount_eur": amount}
# [end:sink]


# [start:quarantine]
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
# [end:quarantine]


# [start:pipeline]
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

    def __init__(self, *, validator: RecordValidator, sink: JsonLinesSink,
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
        self._sink.write_many(to_row(record) for record in accepted)
        return RunSummary(written=len(accepted),
                          rejected=len(self._quarantine.items))
# [end:pipeline]


class Settings:
    """Unchanged singleton (removed in this exercise)."""

    _instance: ClassVar[Settings | None] = None

    def __init__(self) -> None:
        self._env = dict(os.environ)

    @classmethod
    def get_instance(cls) -> Settings:
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def get_min_amount(self) -> float:
        return float(self._env.get("INGEST_MIN_AMOUNT", "0"))

    def get_output_path(self) -> str:
        return self._env.get("INGEST_OUTPUT", "orders.jsonl")

    def get_rejects_path(self) -> str:
        return self._env.get("INGEST_REJECTS", "rejects.txt")


# [start:facade]
class IngestManager:
    """The old entry point, kept for its callers: it only wires the components."""

    def __init__(self) -> None:
        self.settings = Settings.get_instance()
        self.out = open(self.settings.get_output_path(), "w",
                        encoding="utf-8")        # legacy file handling
        self.rejects_file = open(self.settings.get_rejects_path(), "w",
                                 encoding="utf-8")

    def process(self, path: str, dry_run: bool = False) -> int:
        return self._run(path, dry_run, Quarantine())

    def process_strict(self, path: str, dry_run: bool = False) -> int:
        return self._run(path, dry_run, StrictQuarantine())

    def _run(self, path: str, dry_run: bool,
             quarantine: Quarantine | StrictQuarantine) -> int:
        try:
            minimum = Decimal(str(self.settings.get_min_amount()))
            validator = RecordValidator(rates=RATES, min_amount=minimum)
            sink = JsonLinesSink()
            pipeline = IngestPipeline(validator=validator, sink=sink,
                                      quarantine=quarantine)
            summary = pipeline.run(read_order_rows(load_source(path), source=path))
            self.out.write(sink.getvalue())
            self.rejects_file.write("".join(f"{item.error}\n"
                                            for item in quarantine.items))
            print(summary.line())
            self._close(remove=dry_run)
            return summary.exit_code
        except Exception:                        # unchanged until this exercise
            self._close(remove=True)
            print("import failed")
            return 2
# [end:facade]

    def _close(self, remove: bool) -> None:
        self.out.close()
        self.rejects_file.close()
        if remove:
            os.remove(self.settings.get_output_path())
            os.remove(self.settings.get_rejects_path())
