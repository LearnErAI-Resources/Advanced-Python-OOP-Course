"""A generator can be consumed once; the second pass silently sees nothing."""

import csv
from collections.abc import Iterable, Iterator

LINES = ["id,amount", "o1,12.5", "o2,-3", "o3,7.25"]


def parse(lines: Iterable[str]) -> Iterator[dict[str, str]]:
    yield from csv.DictReader(lines)


rows = parse(LINES)                             # a generator: one pass only
total = sum(float(row["amount"]) for row in rows)
count = sum(1 for _ in rows)                    # already exhausted
print(total, count)                             # -> 16.75 0


class OrderSource:
    """A reusable iterable: every pass starts again from the source."""

    def __init__(self, lines: Iterable[str]) -> None:
        self.lines = lines

    def __iter__(self) -> Iterator[dict[str, str]]:
        return parse(self.lines)                # a new generator per pass


source = OrderSource(LINES)
total = sum(float(row["amount"]) for row in source)
count = sum(1 for _ in source)
print(total, count)                             # -> 16.75 3
