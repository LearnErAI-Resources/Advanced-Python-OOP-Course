"""A half-open date range with `in`, `len`, `&` and iteration."""

from collections.abc import Iterator
from datetime import date, timedelta


class DateRange:
    """Days from ``start`` (included) to ``end`` (excluded)."""

    def __init__(self, start: date, end: date) -> None:
        if end < start:
            raise ValueError(f"end {end} is before start {start}")
        self.start, self.end = start, end

    def __repr__(self) -> str:
        return f"DateRange({self.start!r}, {self.end!r})"

    def __len__(self) -> int:
        return (self.end - self.start).days

    def __contains__(self, day: object) -> bool:
        return isinstance(day, date) and self.start <= day < self.end

    def __iter__(self) -> Iterator[date]:
        for offset in range(len(self)):
            yield self.start + timedelta(days=offset)

    def __and__(self, other: object) -> DateRange:
        """The overlap of two ranges; an empty range (falsy) if they are disjoint."""
        if not isinstance(other, DateRange):
            return NotImplemented
        start, end = max(self.start, other.start), min(self.end, other.end)
        return DateRange(start, max(start, end))

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, DateRange):
            return NotImplemented
        return (self.start, self.end) == (other.start, other.end)

    def __hash__(self) -> int:
        return hash((self.start, self.end))
