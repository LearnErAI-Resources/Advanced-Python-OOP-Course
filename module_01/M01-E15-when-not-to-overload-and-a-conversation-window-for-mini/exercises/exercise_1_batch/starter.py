"""A Batch sequence whose slices return a Batch (STARTER - incomplete).

``ingest`` processes records in batches. Each batch remembers its source so
that errors can be traced. Today, slicing a batch or concatenating two batches
loses the source, and batches cannot be compared.
"""

from collections.abc import Iterable, Mapping
from typing import Any

Record = dict[str, Any]


class Batch:
    """Records from one source, processed together."""

    def __init__(self, rows: Iterable[Mapping[str, Any]], *, source: str) -> None:
        self.rows = list(rows)
        self.source = source

    def __len__(self) -> int:
        return len(self.rows)

    def __getitem__(self, index: int | slice) -> Any:
        return self.rows[index]
