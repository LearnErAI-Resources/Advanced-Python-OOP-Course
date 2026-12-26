"""Characterization tests and first safe steps (reference solution).

Part 1 is the characterization harness. Part 2 is the legacy importer after
three behavior-preserving steps: annotations, three extracted functions and
the `strict` flag replaced by two methods. File handling and the singleton are
unchanged on purpose (a later episode changes them).
"""

import io
import json
import os
from collections.abc import Callable, Iterator, Mapping
from contextlib import contextmanager, redirect_stdout
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType, SimpleNamespace
from typing import Any, ClassVar

# ---------------------------------------------------------------- part 1: harness

# [start:snapshot]
@dataclass(frozen=True, slots=True, kw_only=True)
class Snapshot:
    """Everything a run of the importer lets the outside world see."""

    code: int | None                # what process() returned
    printed: str                    # what it printed
    raised: str | None              # an exception that escaped it, if any
    output: str | None              # orders file content, None when absent
    rejects: str | None             # rejects file content, None when absent
# [end:snapshot]


# [start:environment]
LEGACY_VARIABLES = ("INGEST_MIN_AMOUNT", "INGEST_OUTPUT", "INGEST_REJECTS")


@contextmanager
def legacy_environment(values: Mapping[str, str]) -> Iterator[None]:
    """Give the three legacy variables exactly `values`, then restore them."""
    saved = {name: os.environ.get(name) for name in LEGACY_VARIABLES}
    try:
        for name in LEGACY_VARIABLES:
            if name in values:
                os.environ[name] = values[name]
            else:
                os.environ.pop(name, None)       # the machine's value must not leak in
        yield
    finally:
        for name, value in saved.items():
            if value is None:
                os.environ.pop(name, None)       # it was absent: absent again
            else:
                os.environ[name] = value
# [end:environment]


Run = Callable[[Any, str], int]
Target = ModuleType | SimpleNamespace     # anything with Settings and IngestManager


def run_process(manager: Any, path: str) -> int:
    """The default way to run the importer: manager.process(path)."""
    return int(manager.process(path))


# [start:harness]
def snapshot(target: Target, text: str | None, *, environ: Mapping[str, str],
             folder: Path, run: Run = run_process) -> Snapshot:
    """Run target.IngestManager on `text` in `folder`, isolated, and record it all."""
    if {"INGEST_OUTPUT", "INGEST_REJECTS"} & environ.keys():
        raise ValueError("the harness chooses the output paths, inside `folder`")
    source = folder / "orders.csv"
    output, rejects = folder / "orders.jsonl", folder / "rejects.txt"
    if text is not None:                         # None: the missing-file case
        source.write_text(text, encoding="utf-8")
    printed = io.StringIO()
    code: int | None = None
    raised: str | None = None
    values = {**environ, "INGEST_OUTPUT": str(output), "INGEST_REJECTS": str(rejects)}
    with legacy_environment(values):             # 3. environment restored last
        target.Settings._instance = None
        try:
            manager = target.IngestManager.__new__(target.IngestManager)
            try:
                with redirect_stdout(printed):
                    manager.__init__()           # two steps: we keep the object
                    code = run(manager, str(source))   # even if __init__ fails
            except Exception as error:           # part of the observed behavior
                raised = f"{type(error).__name__}: {error}"
            finally:
                close_handles(manager)           # 1. handles first
        finally:
            target.Settings._instance = None     # 2. then the singleton
    return Snapshot(code=code, printed=printed.getvalue(), raised=raised,
                    output=read_or_none(output), rejects=read_or_none(rejects))
# [end:harness]


# [start:cleanup]
def close_handles(manager: Any) -> None:
    """Close the files the legacy left open; closing also flushes them."""
    for name in ("out", "rejects_file"):
        file = getattr(manager, name, None)      # __init__ may have stopped halfway
        if file is not None and not file.closed:
            file.close()


def read_or_none(path: Path) -> str | None:
    return path.read_text(encoding="utf-8") if path.is_file() else None
# [end:cleanup]


# ---------------------------------------------------------------- part 2: refactored

RATES: dict[str, float] = {"EUR": 1.0, "USD": 0.9, "GBP": 1.15}


class Settings:
    """Unchanged singleton (removed in a later episode), now annotated."""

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


class CsvHelpers:
    """Unchanged (removed in a later episode)."""

    @staticmethod
    def split_line(line: str) -> list[str]:
        return [value.strip() for value in line.split(",")]

    @staticmethod
    def to_number(text: str) -> float | None:
        return parse_amount(text)

    @staticmethod
    def quote(text: str) -> str:
        return '"' + text.replace('"', '""') + '"'


# [start:extracted]
def parse_amount(text: str) -> float | None:
    """The legacy number rule: anything float() accepts, else None."""
    try:
        return float(text)
    except ValueError:
        return None


def to_eur(amount: float, currency: str, rates: Mapping[str, float]) -> float:
    """The legacy conversion, quirk included: round(2.675, 2) gives 2.67."""
    return round(amount * rates[currency.upper()], 2)


def format_reject(line: int, message: str) -> str:
    return f"line {line}: {message}\n"
# [end:extracted]


RejectHandler = Callable[[int, str], None]


class IngestManager(CsvHelpers):
    """The god class after the first safe steps; same behavior as the legacy."""

    def __init__(self) -> None:
        self.settings = Settings.get_instance()
        self.out = open(self.settings.get_output_path(), "w",  # legacy file
                        encoding="utf-8")                # handling: a later episode
        self.rejects_file = open(self.settings.get_rejects_path(), "w",
                                 encoding="utf-8")
        self.written = 0
        self.rejected = 0

    # [start:no_flag]
    def process(self, path: str, dry_run: bool = False) -> int:
        """Import `path`; invalid rows go to the rejects file."""
        return self._run(path, dry_run, self._write_reject)

    def process_strict(self, path: str, dry_run: bool = False) -> int:
        """Import `path`; the first invalid row fails the whole run."""
        return self._run(path, dry_run, self._refuse)

    def _write_reject(self, line: int, problem: str) -> None:
        self.rejects_file.write(format_reject(line, problem))
        self.rejected += 1

    @staticmethod
    def _refuse(line: int, problem: str) -> None:
        raise ValueError(problem)
    # [end:no_flag]

    def _run(self, path: str, dry_run: bool, on_reject: RejectHandler) -> int:
        try:
            with open(path, encoding="utf-8") as source:
                lines = source.read().splitlines()
            header = self.split_line(lines[0])
            for number, line in enumerate(lines[1:], start=2):
                if not line.strip():
                    continue
                order = dict(zip(header, self.split_line(line), strict=False))
                problem = self._check(order)
                if problem:
                    on_reject(number, problem)
                    continue
                total = to_eur(float(order["amount"]), order["currency"], RATES)
                if total >= self.settings.get_min_amount():
                    self.out.write(json.dumps({"order_id": order["order_id"],
                                               "customer_id": order["customer_id"],
                                               "amount_eur": f"{total:.2f}"}) + "\n")
                    self.written += 1
            print(f"{self.written} written, {self.rejected} rejected")
            self._close(remove=dry_run)
            return 1 if self.rejected else 0
        except Exception:
            self._close(remove=True)
            print("import failed")
            return 2

    def _check(self, order: dict[str, str]) -> str | None:
        if not order.get("order_id"):
            return "missing order_id"
        amount = parse_amount(order.get("amount", ""))
        if amount is None:
            return "invalid amount"
        if amount <= 0:
            return "amount must be positive"
        if order.get("currency", "").upper() not in RATES:
            return f"unknown currency {order.get('currency', '')}"
        return None

    def _close(self, remove: bool) -> None:
        self.out.close()
        self.rejects_file.close()
        if remove:
            os.remove(self.settings.get_output_path())
            os.remove(self.settings.get_rejects_path())
