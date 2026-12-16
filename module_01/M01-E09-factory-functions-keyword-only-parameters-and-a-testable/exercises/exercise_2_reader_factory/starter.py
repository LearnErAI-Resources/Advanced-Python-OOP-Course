"""A reader factory by file extension (STARTER - incomplete).

``ingest`` reads several file formats. ``open_reader(path)`` must return the
right reader for the file's extension, and teams must be able to plug in new
formats (Parquet, Avro...) without editing the factory.
"""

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


def register_reader(extension: str, reader_class: type[Reader], *,
                    replace: bool = False) -> None:
    """Make ``open_reader`` use ``reader_class`` for ``extension``."""
    raise NotImplementedError


def open_reader(path: str | Path) -> Reader:
    """Return the reader for ``path``'s extension (no file is opened here)."""
    path = Path(path)
    if path.suffix == ".csv":
        return CsvReader(path)
    elif path.suffix == ".jsonl":
        return JsonLinesReader(path)
    raise ValueError("unknown format")
