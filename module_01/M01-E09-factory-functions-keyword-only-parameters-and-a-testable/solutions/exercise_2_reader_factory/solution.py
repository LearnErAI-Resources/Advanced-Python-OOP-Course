"""A reader factory by file extension (REFERENCE SOLUTION)."""

import csv
import json
from pathlib import Path


class Reader:
    """Base class: reads one file into a list of records (dicts)."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def read(self) -> list[dict[str, object]]:
        raise NotImplementedError


class CsvReader(Reader):
    def read(self) -> list[dict[str, object]]:
        with self.path.open(encoding="utf-8", newline="") as file:
            return [dict(row) for row in csv.DictReader(file)]


class JsonLinesReader(Reader):
    def read(self) -> list[dict[str, object]]:
        with self.path.open(encoding="utf-8") as file:
            return [json.loads(line) for line in file if line.strip()]


# [start:core]
READERS: dict[str, type[Reader]] = {".csv": CsvReader, ".jsonl": JsonLinesReader}


def _normalize(extension: str) -> str:
    extension = extension.strip().lower()
    return extension if extension.startswith(".") else "." + extension


def register_reader(extension: str, reader_class: type[Reader], *,
                    replace: bool = False) -> None:
    """Make ``open_reader`` use ``reader_class`` for ``extension``."""
    key = _normalize(extension)
    if key in READERS and not replace:
        raise ValueError(f"a reader is already registered for {key!r}")
    READERS[key] = reader_class


def open_reader(path: str | Path) -> Reader:
    """Return the reader for ``path``'s extension (no file is opened here)."""
    path = Path(path)
    reader_class = READERS.get(path.suffix.lower())
    if reader_class is None:
        known = ", ".join(sorted(READERS))
        found = repr(path.suffix) if path.suffix else "a file without extension"
        raise ValueError(f"no reader for {found}; known: {known}")
    return reader_class(path)
# [end:core]
