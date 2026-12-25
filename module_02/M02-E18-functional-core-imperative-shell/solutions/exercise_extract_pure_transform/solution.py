"""Extract a pure transform from an I/O-heavy job (reference solution)."""

import csv
import json
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass
from datetime import date
from pathlib import Path

Row = Mapping[str, str]                        # a CSV row, as csv.DictReader gives it


# [start:core]
@dataclass(frozen=True, slots=True)
class DailyReport:
    day: date
    totals: tuple[tuple[str, float], ...]      # (customer, total), sorted by customer
    skipped: int                               # rows of the day in an unknown currency

    def to_json(self) -> dict[str, object]:
        return {"day": self.day.isoformat(), "totals": dict(self.totals),
                "skipped": self.skipped}


def build_report(orders: Iterable[Row], *, rates: Mapping[str, float], day: date,
                 min_amount: float = 0.0) -> DailyReport:
    """Functional core: every input is a parameter; no file, clock or global."""
    totals: dict[str, float] = {}
    skipped = 0
    for row in orders:
        if row["day"] != day.isoformat():
            continue
        rate = rates.get(row["currency"])
        if rate is None:
            skipped += 1
            continue
        amount = float(row["amount"]) * rate
        if amount >= min_amount:
            totals[row["customer"]] = totals.get(row["customer"], 0.0) + amount
    return DailyReport(day=day, skipped=skipped,
                       totals=tuple((customer, round(total, 2))
                                    for customer, total in sorted(totals.items())))
# [end:core]


# [start:shell]
def run_daily_report(*, orders_path: Path, rates_path: Path, out_path: Path,
                     clock: Callable[[], date], min_amount: float = 0.0) -> DailyReport:
    """Imperative shell: reads the files and the clock, calls the core, writes."""
    with open(orders_path, newline="", encoding="utf-8") as file:
        orders = list(csv.DictReader(file))
    rates = json.loads(rates_path.read_text(encoding="utf-8"))
    report = build_report(orders, rates=rates, day=clock(), min_amount=min_amount)
    out_path.write_text(json.dumps(report.to_json()), encoding="utf-8")
    return report
# [end:shell]
