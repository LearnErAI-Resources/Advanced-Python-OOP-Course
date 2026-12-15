"""Validate data in __init__; open and close the file in a function."""

import csv
from collections.abc import Iterable, Mapping
from pathlib import Path

SAMPLE = Path(__file__).with_name("orders_sample.csv")  # next to this script


class OrderBatch:
    """Validated orders. Built from rows, so a test needs no file."""

    def __init__(self, rows: Iterable[Mapping[str, str]]) -> None:
        orders = [dict(row) for row in rows]
        bad = [order["id"] for order in orders if float(order["amount"]) < 0]
        if bad:
            raise ValueError(f"negative amount in orders {bad}")
        self.orders = orders


def read_orders(path: Path) -> OrderBatch:
    """Read a CSV of orders; the file is closed even if validation fails."""
    with path.open(encoding="utf-8", newline="") as file:
        return OrderBatch(csv.DictReader(file))


batch = OrderBatch([{"id": "o1", "amount": "12.50"}])
print(len(batch.orders))                  # -> 1

try:
    read_orders(SAMPLE)
except ValueError as error:
    print(error)                          # -> negative amount in orders ['o2']
