"""From a loader hierarchy to reader + parser (STARTER).

ingest loads records from local files and from an object store (S3 in
production; ObjectStore below simulates it in memory). Today, CsvLoader reads
a local CSV file and S3CsvLoader inherits from it to read the object store
instead. JSON Lines support would need two more subclasses, and every new
source or format multiplies the classes.

Your task: keep ObjectStore, CsvLoader and S3CsvLoader as they are, and add
a composed design next to them:

- FileSource(path) and ObjectStoreSource(store, key): each has read_text(),
  which returns the whole text (the object store is read once per call).
- parse_csv(text) and parse_json_lines(text): functions that turn text into a
  list of records (dicts); JSON Lines ignores blank lines.
- RecordLoader(source, parse): load() reads the source once and returns
  parse(text). parse is any function that takes the text and returns a list
  of records, so a new format needs a new function, not a new class.
- For CSV data, RecordLoader returns exactly what CsvLoader / S3CsvLoader
  returned.
"""

import csv
import io
from pathlib import Path
from typing import override


class ObjectStore:
    """In-memory stand-in for an object store such as S3: keys map to text."""

    def __init__(self) -> None:
        self._objects: dict[str, str] = {}
        self._gets = 0

    @property
    def gets(self) -> int:
        """How many objects have been downloaded so far."""
        return self._gets

    def put(self, key: str, text: str) -> None:
        self._objects[key] = text

    def get(self, key: str) -> str:
        self._gets += 1
        return self._objects[key]


class CsvLoader:
    """Loads the records of a local CSV file."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def read_text(self) -> str:
        return self.path.read_text(encoding="utf-8")

    def load(self) -> list[dict[str, str]]:
        return [dict(row) for row in csv.DictReader(io.StringIO(self.read_text()))]


class S3CsvLoader(CsvLoader):
    """Loads the records of a CSV object; inherits parsing, replaces reading."""

    def __init__(self, store: ObjectStore, key: str) -> None:
        super().__init__(Path(key))          # a "path" that is not a file
        self.store = store
        self.key = key

    @override
    def read_text(self) -> str:
        return self.store.get(self.key)
