"""The nightly order import as it runs today (anti-pattern: the workshop's legacy code).

Frozen reference: the workshop refactors copies of this file and compares their
behavior with it. Every smell is deliberate; do not fix anything here.
"""

import json
import os

# [start:settings]
RATES = {"EUR": 1.0, "USD": 0.9, "GBP": 1.15}


class Settings:
    """One shared configuration object (anti-pattern: singleton with getters)."""

    _instance = None

    def __init__(self):
        self._env = dict(os.environ)           # read once, kept forever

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
# [end:settings]


# [start:helpers]
class CsvHelpers:
    """Static helpers shared by inheritance (anti-pattern: inheritance for reuse)."""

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
# [end:helpers]


# [start:manager]
class IngestManager(CsvHelpers):
    """Reads, checks, converts, writes and reports (anti-pattern: god class)."""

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
# [end:manager]

    # [start:envy]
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
    # [end:envy]

    def _close(self, remove):
        self.out.close()
        self.rejects_file.close()
        if remove:
            os.remove(self.settings.get_output_path())
            os.remove(self.settings.get_rejects_path())
