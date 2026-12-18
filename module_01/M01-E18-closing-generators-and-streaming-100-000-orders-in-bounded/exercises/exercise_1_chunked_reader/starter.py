"""A chunked file reader class (STARTER - contains bugs).

Log and export files in ``ingest`` can be several gigabytes. A
``ChunkedFileReader`` yields their lines in chunks of ``chunk_size`` lines, so
the pipeline never holds the whole file. Today the second pass is empty, and
the file is never closed.
"""

from collections.abc import Iterator
from pathlib import Path


class ChunkedFileReader:
    """Lines of a text file, in lists of ``chunk_size`` lines."""

    def __init__(self, path: Path, chunk_size: int) -> None:
        self.path = path
        self.chunk_size = chunk_size
        self.file = path.open(encoding="utf-8")

    def __iter__(self) -> Iterator[list[str]]:
        chunk: list[str] = []
        for line in self.file:
            chunk.append(line)
            if len(chunk) == self.chunk_size:
                yield chunk
                chunk = []
