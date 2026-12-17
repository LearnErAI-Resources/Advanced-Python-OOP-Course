"""A read-only Schema as a Mapping (REFERENCE SOLUTION)."""

from collections.abc import Iterator, Mapping
from typing import Self

ALLOWED_TYPES = ("int", "float", "str", "bool", "datetime")


class Schema(Mapping[str, str]):
    """Column name -> type name. Read-only: build new schemas instead."""

    def __init__(self, columns: Mapping[str, str]) -> None:
        clean = {name.strip(): type_name for name, type_name in columns.items()}
        unknown = {n: t for n, t in clean.items() if t not in ALLOWED_TYPES}
        if unknown:
            raise ValueError(f"unknown types: {unknown}")
        self._columns = clean  # a private copy: nobody else can modify it

    # [start:core]
    def __getitem__(self, name: str) -> str:
        return self._columns[name]

    def __iter__(self) -> Iterator[str]:
        return iter(self._columns)

    def __len__(self) -> int:
        return len(self._columns)

    def __repr__(self) -> str:
        return f"Schema({self._columns!r})"

    def select(self, *names: str) -> Self:
        """A new schema with only ``names``, in that order."""
        missing = [name for name in names if name not in self]
        if missing:
            raise KeyError(f"unknown columns: {missing}")
        return type(self)({name: self[name] for name in names})

    def __or__(self, other: object) -> Self:
        """Merge two schemas; a column may not change type."""
        if not isinstance(other, Mapping):
            return NotImplemented
        conflicts = sorted(n for n in other if n in self and self[n] != other[n])
        if conflicts:
            raise ValueError(f"conflicting types for {conflicts}")
        return type(self)({**self, **other})
    # [end:core]
