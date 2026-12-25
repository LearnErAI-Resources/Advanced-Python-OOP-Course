"""Extract a pure transform from an I/O-heavy job (STARTER).

DailyReportJob.run() works, but it reads the CSV file, the rates file and
the clock, applies the business rules and writes the JSON report in one
method: testing a rule needs real files and today's date.

Your task: split it, keeping the same behavior.

- DailyReport(day, totals, skipped): a frozen dataclass. totals is a tuple
  of (customer, total) pairs sorted by customer, totals rounded to 2
  decimals; skipped counts the rows of the day whose currency has no rate.
  to_json() returns {"day": "YYYY-MM-DD", "totals": {...}, "skipped": n}.
- build_report(orders, *, rates, day, min_amount=0.0) -> DailyReport: the
  functional core. orders are CSV rows (dicts of strings: day, customer,
  amount, currency). Only rows of `day` count; amount * rate is compared
  with min_amount after conversion. No file access, no clock, no global
  state, and the inputs are not modified.
- run_daily_report(*, orders_path, rates_path, out_path, clock,
  min_amount=0.0) -> DailyReport: the imperative shell. It reads both
  files, gets the day from clock() (a datetime.date), calls build_report, writes
  report.to_json() as JSON, and returns the report.
"""

import csv
import json
from datetime import date
from pathlib import Path


class DailyReportJob:
    def __init__(self, orders_path: Path, rates_path: Path, out_path: Path,
                 min_amount: float = 0.0) -> None:
        self.orders_path = orders_path
        self.rates_path = rates_path
        self.out_path = out_path
        self.min_amount = min_amount

    def run(self) -> None:
        day = date.today()
        rates = json.loads(Path(self.rates_path).read_text(encoding="utf-8"))
        totals: dict[str, float] = {}
        skipped = 0
        with open(self.orders_path, newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                if row["day"] != day.isoformat():
                    continue
                rate = rates.get(row["currency"])
                if rate is None:
                    skipped += 1
                    continue
                amount = float(row["amount"]) * rate
                if amount >= self.min_amount:
                    totals[row["customer"]] = totals.get(row["customer"], 0.0) + amount
        report = {"day": day.isoformat(),
                  "totals": {customer: round(total, 2)
                             for customer, total in sorted(totals.items())},
                  "skipped": skipped}
        Path(self.out_path).write_text(json.dumps(report), encoding="utf-8")
