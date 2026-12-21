"""Fragile base class: a subclass breaks when its base changes an internal call (anti-pattern)."""

from typing import override


class ListSink:
    """Version 2 of a library class: write_many now reuses write."""

    def __init__(self) -> None:
        self.rows: list[dict[str, object]] = []

    def write(self, row: dict[str, object]) -> None:
        self.rows.append(row)

    def write_many(self, rows: list[dict[str, object]]) -> None:
        for row in rows:
            self.write(row)                  # version 1 appended directly


class CountingSink(ListSink):
    """Written against version 1: counts in both methods."""

    def __init__(self) -> None:
        super().__init__()
        self.count = 0

    @override
    def write(self, row: dict[str, object]) -> None:
        self.count += 1
        super().write(row)

    @override
    def write_many(self, rows: list[dict[str, object]]) -> None:
        self.count += len(rows)
        super().write_many(rows)             # now also calls self.write


sink = CountingSink()
sink.write_many([{"id": 1}, {"id": 2}])
print(len(sink.rows), sink.count)            # -> 2 4
