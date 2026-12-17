"""A Batch sequence whose slices return a Batch (REFERENCE SOLUTION)."""

from collections.abc import Iterable, Mapping, Sequence
from typing import Any, Self, overload

Record = dict[str, Any]


class Batch(Sequence[Record]):
    """Records from one source, processed together."""

    def __init__(self, rows: Iterable[Mapping[str, Any]], *, source: str) -> None:
        self._rows = [dict(row) for row in rows]  # copies: the batch owns its rows
        self.source = source

    def __repr__(self) -> str:
        return f"Batch(source={self.source!r}, size={len(self)})"

    def __len__(self) -> int:
        return len(self._rows)

    @overload
    def __getitem__(self, index: int) -> Record: ...
    @overload
    def __getitem__(self, index: slice) -> Self: ...
    def __getitem__(self, index: int | slice) -> Record | Self:
        if isinstance(index, slice):
            return type(self)(self._rows[index], source=self.source)
        return dict(self._rows[index])

    def __add__(self, other: object) -> Self:
        if not isinstance(other, Batch):
            return NotImplemented
        source = self.source if other.source == self.source else (
            f"{self.source}+{other.source}")
        return type(self)([*self._rows, *other._rows], source=source)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Batch):
            return NotImplemented
        return (self.source, self._rows) == (other.source, other._rows)
