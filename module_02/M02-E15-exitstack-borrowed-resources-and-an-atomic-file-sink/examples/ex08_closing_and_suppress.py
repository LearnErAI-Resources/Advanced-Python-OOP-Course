"""closing() for a generator that holds a file; suppress() for an expected error."""

import tempfile
from collections.abc import Iterator
from contextlib import closing, suppress
from pathlib import Path

folder = tempfile.TemporaryDirectory()
path = Path(folder.name) / "orders.csv"
path.write_text("id,amount\n1,12.5\n2,3.0\n", encoding="utf-8")


def read_lines(path: Path) -> Iterator[str]:
    """A generator that holds an open file."""
    try:
        with open(path, encoding="utf-8") as file:
            for line in file:
                yield line.strip()
    finally:
        print("file closed")


with closing(read_lines(path)) as lines:     # calls lines.close() at the end
    print(next(lines))                        # -> id,amount
print("after the block")                      # -> after the block

temp = path.with_suffix(".tmp")
temp.write_text("partial", encoding="utf-8")
for _ in range(2):
    with suppress(FileNotFoundError):         # already gone the second time: fine
        temp.unlink()
print(temp.exists())                          # -> False
folder.cleanup()
