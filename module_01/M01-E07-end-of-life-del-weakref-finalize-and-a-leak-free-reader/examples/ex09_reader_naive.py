"""An order reader that does everything in __init__ (anti-pattern)."""

import csv
from pathlib import Path

SAMPLE = Path(__file__).with_name("orders_sample.csv")  # next to this script


class OrderFileReader:
    def __init__(self, path: Path) -> None:
        self.file = path.open(encoding="utf-8", newline="")  # I/O at construction
        self.rows = list(csv.DictReader(self.file))           # reads everything
        for row in self.rows:
            if float(row["amount"]) < 0:                      # fails halfway...
                raise ValueError(f"negative amount in order {row['id']}")
        # ...and then nobody closes self.file: the object was never returned


try:
    OrderFileReader(SAMPLE)
except ValueError as error:
    print(error)                          # -> negative amount in order o2
