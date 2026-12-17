"""A date range, first attempt (to fix)."""

from datetime import date


class DateRange:
    """Days from start (included) to end (excluded)."""

    def __init__(self, start: date, end: date) -> None:
        self.start, self.end = start, end

    def __len__(self) -> int:
        return (self.end - self.start).days

    def __contains__(self, day: date) -> bool:
        return self.start <= day <= self.end            # includes the end day

    def __and__(self, other: DateRange) -> DateRange:
        return DateRange(max(self.start, other.start), min(self.end, other.end))
