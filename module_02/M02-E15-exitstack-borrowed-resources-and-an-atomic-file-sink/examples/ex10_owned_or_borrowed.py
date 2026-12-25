"""Close what you open, never what you are given."""

import io
import tempfile
from contextlib import AbstractContextManager, nullcontext
from pathlib import Path
from typing import TextIO


def count_rows(source: Path | TextIO) -> int:
    """Data rows of a CSV given as a path (opened here) or as an open stream."""
    manager: AbstractContextManager[TextIO]
    if isinstance(source, Path):
        manager = open(source, encoding="utf-8")   # owned: closed by the `with`
    else:
        manager = nullcontext(source)              # borrowed: left open
    with manager as stream:
        return sum(1 for _ in stream) - 1          # minus the header


def count_rows_greedy(stream: TextIO) -> int:
    """Anti-pattern: closes a stream it was given."""
    with stream:
        return sum(1 for _ in stream) - 1


shared = io.StringIO("id,amount\n1,12.5\n2,3.0\n")
print(count_rows(shared), shared.closed)          # -> 2 False
count_rows_greedy(shared)
print(shared.closed)                              # -> True

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "orders.csv"
    path.write_text("id,amount\n1,12.5\n", encoding="utf-8")
    print(count_rows(path))                       # -> 1
