"""Cleanup written as the last line is skipped by an exception; `with` is not."""

import tempfile
from pathlib import Path
from typing import TextIO

folder = tempfile.TemporaryDirectory()
path = Path(folder.name) / "orders.csv"
path.write_text("id,amount\n1,12.5\n2,abc\n", encoding="utf-8")
opened: list[TextIO] = []                     # keeps each file to inspect it later


def total_last_line(path: Path) -> float:
    file = open(path, encoding="utf-8")
    opened.append(file)
    total = sum(float(line.strip().split(",")[1]) for line in file.readlines()[1:])
    file.close()                              # skipped when a line is bad
    return total


def total_with(path: Path) -> float:
    with open(path, encoding="utf-8") as file:
        opened.append(file)
        return sum(float(line.strip().split(",")[1]) for line in file.readlines()[1:])


for read in (total_last_line, total_with):
    try:
        read(path)
    except ValueError as error:
        print(read.__name__, "failed:", error)

print(opened[0].closed)                       # -> False
print(opened[1].closed)                       # -> True
opened[0].close()                             # or the folder cannot be removed on Windows
folder.cleanup()
