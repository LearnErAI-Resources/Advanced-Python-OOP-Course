"""A generator's `finally` runs when it is exhausted, closed or collected."""

import tempfile
from collections.abc import Iterator
from pathlib import Path


def numbered_lines(path: Path) -> Iterator[str]:
    file = path.open(encoding="utf-8")
    try:
        for number, line in enumerate(file, start=1):
            yield f"{number}: {line.rstrip()}"
    finally:
        file.close()                     # runs even if the consumer stops early
        print("file closed")


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "log.txt"
    path.write_text("a\nb\nc\n", encoding="utf-8")

    lines = numbered_lines(path)
    print(next(lines))                   # -> 1: a
    lines.close()                        # -> file closed
    print(list(lines))                   # -> []

    everything = list(numbered_lines(path))   # -> file closed
    print(everything[-1])                    # -> 3: c
