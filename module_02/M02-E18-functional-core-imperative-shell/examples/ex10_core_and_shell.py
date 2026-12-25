"""A pure functional core, called by a thin imperative shell."""

import json
import tempfile
from collections.abc import Callable
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any

Order = dict[str, Any]


# [start:core]
def daily_totals(orders: list[Order], *, day: date, min_amount: float) -> dict[str, Any]:
    """Functional core: plain values in, plain values out; no I/O, no clock."""
    kept = [order for order in orders
            if order["day"] == day.isoformat() and order["amount"] >= min_amount]
    return {"day": day.isoformat(), "count": len(kept),
            "total": round(sum(order["amount"] for order in kept), 2)}
# [end:core]


# [start:shell]
def run(orders_path: Path, report_path: Path, *, clock: Callable[[], datetime],
        min_amount: float) -> None:
    """Imperative shell: reads, asks the clock, calls the core, writes."""
    orders = json.loads(orders_path.read_text(encoding="utf-8"))
    report = daily_totals(orders, day=clock().date(), min_amount=min_amount)
    report_path.write_text(json.dumps(report), encoding="utf-8")
# [end:shell]


# [start:demo]
ORDERS = [{"day": "2026-11-20", "amount": 12.5}, {"day": "2026-11-20", "amount": 3.0},
          {"day": "2026-11-19", "amount": 40.0}]
report = daily_totals(ORDERS, day=date(2026, 11, 20), min_amount=5.0)
print(report)                       # -> {'day': '2026-11-20', 'count': 1, 'total': 12.5}

with tempfile.TemporaryDirectory() as folder:
    orders_path, report_path = Path(folder) / "orders.json", Path(folder) / "report.json"
    orders_path.write_text(json.dumps(ORDERS), encoding="utf-8")
    run(orders_path, report_path, min_amount=0.0,
        clock=lambda: datetime(2026, 11, 20, 23, 30, tzinfo=UTC))
    print(report_path.read_text(encoding="utf-8"))   # -> {"day": "2026-11-20", "count": 2, "total": 15.5}
# [end:demo]
