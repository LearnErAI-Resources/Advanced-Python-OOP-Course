"""From a loader hierarchy to reader + parser (REFERENCE SOLUTION)."""

import csv
import io
import json
from collections.abc import Callable
from pathlib import Path
from typing import override

Record = dict[str, object]
Parser = Callable[[str], list[Record]]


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


# The original hierarchy, kept for comparison (not used by the composed design).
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


# [start:core]
class FileSource:
    """The text of a local file."""

    def __init__(self, path: Path) -> None:
        self._path = path

    def read_text(self) -> str:
        return self._path.read_text(encoding="utf-8")


class ObjectStoreSource:
    """The text of one object in an object store."""

    def __init__(self, store: ObjectStore, key: str) -> None:
        self._store = store
        self._key = key

    def read_text(self) -> str:
        return self._store.get(self._key)


def parse_csv(text: str) -> list[Record]:
    return [dict(row) for row in csv.DictReader(io.StringIO(text))]


def parse_json_lines(text: str) -> list[Record]:
    return [json.loads(line) for line in text.splitlines() if line.strip()]


class RecordLoader:
    """Loads records: a source provides the text, a parser turns it into records."""

    def __init__(self, source: FileSource | ObjectStoreSource, parse: Parser) -> None:
        self._source = source                # where the text comes from
        self._parse = parse                  # how the text becomes records

    def load(self) -> list[Record]:
        return self._parse(self._source.read_text())   # one read per load
# [end:core]
