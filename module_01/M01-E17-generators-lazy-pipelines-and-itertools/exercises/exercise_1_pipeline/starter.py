"""A read -> validate -> transform pipeline (STARTER - not lazy).

The ``ingest`` order pipeline reads CSV lines, rejects invalid rows, and
normalizes the valid ones. Files are too large for lists: each stage must be
a generator, and invalid rows must be reported without stopping the stream.
"""

import csv
from collections.abc import Callable, Iterable
from typing import Any

Row = dict[str, Any]


def read_rows(lines: Iterable[str]) -> list[Row]:
    return list(csv.DictReader(lines))


def validate(rows: Iterable[Row], on_reject: Callable[[Row, str], None]) -> list[Row]:
    valid = []
    for row in rows:
        if float(row["amount"]) < 0:
            on_reject(row, "negative amount")
        else:
            valid.append(row)
    return valid


def transform(rows: Iterable[Row]) -> list[Row]:
    for row in rows:
        row["amount"] = float(row["amount"])
        row["country"] = row["country"].upper()
    return list(rows)


def run_pipeline(lines: Iterable[str],
                 on_reject: Callable[[Row, str], None]) -> list[Row]:
    return transform(validate(read_rows(lines), on_reject))
