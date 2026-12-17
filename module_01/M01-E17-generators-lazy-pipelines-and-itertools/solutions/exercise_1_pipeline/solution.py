"""A read -> validate -> transform pipeline (REFERENCE SOLUTION)."""

import csv
from collections.abc import Callable, Iterable, Iterator
from typing import Any

Row = dict[str, Any]
RejectHandler = Callable[[Row, str], None]


def read_rows(lines: Iterable[str]) -> Iterator[Row]:
    """Parse CSV lines (the first one is the header), one row at a time."""
    yield from csv.DictReader(lines)


def _problem(row: Row) -> str | None:
    """The reason a row is invalid, or None."""
    if not (row.get("id") or "").strip():
        return "missing id"
    try:
        amount = float(row.get("amount") or "")
    except ValueError:
        return "invalid amount"
    return "negative amount" if amount < 0 else None


def validate(rows: Iterable[Row], *, on_reject: RejectHandler) -> Iterator[Row]:
    """Yield valid rows; report each invalid one and keep going."""
    for row in rows:
        reason = _problem(row)
        if reason is None:
            yield row
        else:
            on_reject(row, reason)


def transform(rows: Iterable[Row]) -> Iterator[Row]:
    """Yield normalized copies: float amount, upper-case country, clean id."""
    for row in rows:
        yield {**row, "id": row["id"].strip(), "amount": float(row["amount"]),
               "country": (row.get("country") or "").strip().upper()}


def run_pipeline(lines: Iterable[str], *, on_reject: RejectHandler) -> Iterator[Row]:
    """Compose the stages; nothing runs until the result is iterated."""
    return transform(validate(read_rows(lines), on_reject=on_reject))
