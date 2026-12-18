"""Read the whole file into a list, then batch it (anti-pattern for large files)."""

import csv
import tempfile
import tracemalloc
from pathlib import Path


def read_batches(path: Path, size: int) -> list[list[dict[str, str]]]:
    with path.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))          # every row in memory at once
    return [rows[i:i + size] for i in range(0, len(rows), size)]


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "orders.csv"
    path.write_text("id,amount\n" + "".join(f"o{i},{i}.5\n" for i in range(100_000)),
                    encoding="utf-8")

    tracemalloc.start()
    batches = read_batches(path, size=1_000)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()

    print(len(batches))                            # -> 100
    print(peak > 10_000_000)                       # -> True
