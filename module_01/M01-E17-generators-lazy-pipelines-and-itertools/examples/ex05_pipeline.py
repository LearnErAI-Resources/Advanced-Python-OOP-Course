"""A generator pipeline: each stage pulls one row at a time from the previous one."""

import csv
from collections.abc import Iterable, Iterator
from itertools import chain, count, islice

Row = dict[str, str]


def read_rows(lines: Iterable[str]) -> Iterator[Row]:
    yield from csv.DictReader(lines)


def parse_amounts(rows: Iterable[Row]) -> Iterator[dict[str, object]]:
    for row in rows:
        try:
            amount = float(row["amount"])
        except ValueError:
            continue                          # skip it
        yield {**row, "amount": amount}


def in_country(rows: Iterable[dict[str, object]], country: str) -> Iterator[dict[str, object]]:
    return (row for row in rows if str(row["country"]).upper() == country)


LINES = ["id,amount,country", "o1,12.5,fr", "o2,oops,de", "o3,7.25,FR", "o4,30,it"]
pipeline = in_country(parse_amounts(read_rows(LINES)), "FR")
print(type(pipeline).__name__)                # -> generator
print([row["id"] for row in pipeline])        # -> ['o1', 'o3']

# The same stages work on an endless source: memory stays bounded.
endless = chain(["id,amount,country"], (f"o{i},{i},fr" for i in count(1)))
first = islice(in_country(parse_amounts(read_rows(endless)), "FR"), 3)
print([row["id"] for row in first])           # -> ['o1', 'o2', 'o3']
