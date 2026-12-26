"""Characterization tests and first safe steps (STARTER).

Below is the legacy importer, copied from legacy.py (the frozen reference that
the tests load). Nobody dares to change it: first build a safety net, then
make three small steps that change no observable behavior.

Part 1 - the characterization harness:

- snapshot(target, text, *, environ, folder, run=run_process) -> Snapshot
  runs target.IngestManager (target is legacy.py or this module) on `text`
  written to folder/"orders.csv" (text=None: no input file) and records the
  five channels of Snapshot.
- The harness chooses the output paths (folder/"orders.jsonl" and
  folder/"rejects.txt"); INGEST_OUTPUT or INGEST_REJECTS in `environ` is a
  ValueError.
- legacy_environment(values): a @contextmanager giving the three
  LEGACY_VARIABLES exactly `values` (set the ones present, remove the others)
  and restoring their previous state in `finally`.
- Reset target.Settings._instance to None before and after the run.
- Capture stdout with contextlib.redirect_stdout; record an exception that
  escapes the legacy code in `raised` ("<TypeName>: <message>").
- Close the manager's `out` and `rejects_file` if they are open, even when
  __init__ failed halfway; read the files only after that.
- Cleanup order: handles, then the singleton, then the environment.

Part 2 - three safe steps in this file (the tests compare with legacy.py):

- add type annotations (mypy --strict passes);
- extract module functions parse_amount(text) -> float | None,
  to_eur(amount, currency, rates) -> float (keep round(..., 2): 2.675 stays
  2.67) and format_reject(line, message) -> str;
- replace the `strict` flag of process() by a second method
  process_strict(path, dry_run=False); keep dry_run (a later episode removes it).
"""

import json
import os
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True, slots=True, kw_only=True)
class Snapshot:
    """Everything a run of the importer lets the outside world see (given)."""

    code: int | None
    printed: str
    raised: str | None
    output: str | None
    rejects: str | None


LEGACY_VARIABLES = ("INGEST_MIN_AMOUNT", "INGEST_OUTPUT", "INGEST_REJECTS")
Run = Callable[[Any, str], int]


def run_process(manager: Any, path: str) -> int:
    """The default way to run the importer (given)."""
    return int(manager.process(path))


def snapshot(target: Any, text: str | None, *, environ: Mapping[str, str],
             folder: Path, run: Run = run_process) -> Snapshot:
    raise NotImplementedError("write the characterization harness")


# ---------------------------------------------------------------- the legacy code

RATES = {"EUR": 1.0, "USD": 0.9, "GBP": 1.15}


class Settings:
    _instance = None

    def __init__(self):
        self._env = dict(os.environ)

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def get_min_amount(self):
        return float(self._env.get("INGEST_MIN_AMOUNT", "0"))

    def get_output_path(self):
        return self._env.get("INGEST_OUTPUT", "orders.jsonl")

    def get_rejects_path(self):
        return self._env.get("INGEST_REJECTS", "rejects.txt")


class CsvHelpers:
    @staticmethod
    def split_line(line):
        return [value.strip() for value in line.split(",")]

    @staticmethod
    def to_number(text):
        try:
            return float(text)
        except ValueError:
            return None

    @staticmethod
    def quote(text):
        return '"' + text.replace('"', '""') + '"'


class IngestManager(CsvHelpers):
    def __init__(self):
        self.settings = Settings.get_instance()
        self.out = open(self.settings.get_output_path(), "w", encoding="utf-8")
        self.rejects_file = open(self.settings.get_rejects_path(), "w",
                                 encoding="utf-8")
        self.written = 0
        self.rejected = 0

    def process(self, path, dry_run=False, strict=False):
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
                    if strict:
                        raise ValueError(problem)
                    self.rejects_file.write(f"line {number}: {problem}\n")
                    self.rejected += 1
                    continue
                total = self._total(order)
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

    def _check(self, order):
        if not order.get("order_id"):
            return "missing order_id"
        amount = self.to_number(order.get("amount", ""))
        if amount is None:
            return "invalid amount"
        if amount <= 0:
            return "amount must be positive"
        if order.get("currency", "").upper() not in RATES:
            return f"unknown currency {order.get('currency', '')}"
        return None

    def _total(self, order):
        rate = RATES[order["currency"].upper()]
        return round(float(order["amount"]) * rate, 2)

    def _close(self, remove):
        self.out.close()
        self.rejects_file.close()
        if remove:
            os.remove(self.settings.get_output_path())
            os.remove(self.settings.get_rejects_path())
