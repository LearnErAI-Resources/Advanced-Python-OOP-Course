"""Reader, validator and sink components with domain errors (STARTER).

This file is the previous exercise's reference solution (its harness is now harness.py,
given). IngestManager still reads, validates, converts, filters and writes:
split it into components that report domain errors. Keep IngestManager as a
thin facade (no base class) so its callers do not change; keep its file
handling and the Settings singleton (a later episode replaces them).

- IngestError, SourceError(source, reason), RecordError(line, reason):
  the domain error hierarchy; str(RecordError(4, "x")) is "line 4: x".
- load_source(path, *, encoding="utf-8") -> str: an OSError becomes a
  SourceError chained with `from`.
- read_order_rows(text, *, source) -> iterator of (line, raw, row): line
  numbers from 2, blank lines skipped; text without a header line is a
  SourceError (the legacy failed on it too).
- OrderRecord(*, order_id, customer_id, amount: Decimal, currency): a local
  copy of the frozen order record; in_eur(rates) returns the record in EUR,
  with the exact converted amount (0.001 EUR stays a valid record).
- RecordValidator(*, rates, min_amount: Decimal).validate(line, row) ->
  OrderRecord | None: the legacy rules and messages, in the legacy order;
  the record is returned in EUR; None when its amount rounded to the cent
  is below the minimum. RATES maps
  currency codes to Decimal rates. A nan amount is an "invalid amount";
  an infinite one, or one beyond the float range (1e400), is written as
  "inf" like the legacy; 1e30 is rounded to the exact cent; a row without a
  customer_id column fails the whole run with an IngestError (the legacy
  failed too).
- JsonLinesSink: write_many(rows), getvalue(); to_row(record) gives the
  legacy JSON fields (order_id, customer_id, amount_eur as a string).
- Quarantine: add(line, raw, error), items. StrictQuarantine:
  add() raises the error (strict mode as a collaborator, not a flag).
- IngestPipeline(*, validator, sink, quarantine).run(rows) -> RunSummary
  (written, rejected; line() and exit_code): it composes, nothing more.
- CsvHelpers disappears: nothing inherits helpers any more.
- Deliberate change 1, in its own step after the split is green: amounts are
  Decimal, and to_cent(amount) rounds them to the cent with ROUND_HALF_UP
  where the legacy rounded: against the minimum and in to_row()
  (2.675 -> 2.68; the legacy wrote 2.67; 0.001 -> 0.00 in both). The tests
  state this difference explicitly.
"""

import json
import os
from collections.abc import Callable, Mapping
from typing import ClassVar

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
    """Unchanged (removed in this exercise)."""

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
        self.out = open(self.settings.get_output_path(), "w",
                        encoding="utf-8")        # legacy file handling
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
