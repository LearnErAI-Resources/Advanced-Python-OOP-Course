"""A reusable, streaming source of batches: memory bounded by one batch."""

import csv
import tempfile
import tracemalloc
from collections.abc import Iterator
from itertools import batched
from pathlib import Path

Row = dict[str, str]


class OrderFile:
    """Batches of rows from a CSV file. Every pass re-reads the file."""

    def __init__(self, path: Path, *, batch_size: int) -> None:
        if batch_size < 1:
            raise ValueError("batch_size must be at least 1")
        self.path, self.batch_size = path, batch_size

    def __repr__(self) -> str:
        return f"OrderFile({self.path.name!r}, batch_size={self.batch_size})"

    def __iter__(self) -> Iterator[tuple[Row, ...]]:
        with self.path.open(encoding="utf-8", newline="") as file:
            yield from batched(csv.DictReader(file), self.batch_size, strict=False)


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "orders.csv"
    path.write_text("id,amount\n" + "".join(f"o{i},{i}.5\n" for i in range(100_000)),
                    encoding="utf-8")
    orders = OrderFile(path, batch_size=1_000)

    tracemalloc.start()
    count = sum(1 for _ in orders)                 # one batch alive at a time
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()

    print(orders, count)          # -> OrderFile('orders.csv', batch_size=1000) 100
    print(peak < 2_000_000)                        # -> True
    print(sum(len(batch) for batch in orders))     # -> 100000
