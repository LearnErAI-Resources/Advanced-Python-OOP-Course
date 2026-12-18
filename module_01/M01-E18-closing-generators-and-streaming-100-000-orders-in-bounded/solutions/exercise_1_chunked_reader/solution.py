"""A chunked file reader class (REFERENCE SOLUTION)."""

from collections.abc import Iterator
from itertools import batched
from pathlib import Path


class ChunkedFileReader:
    """Lines of a text file, in lists of ``chunk_size`` lines. Reusable."""

    def __init__(self, path: Path, *, chunk_size: int) -> None:
        if chunk_size < 1:
            raise ValueError(f"chunk_size must be at least 1, got {chunk_size}")
        self.path, self.chunk_size = path, chunk_size  # no I/O here

    def __repr__(self) -> str:
        return f"ChunkedFileReader({str(self.path)!r}, chunk_size={self.chunk_size})"

    def __iter__(self) -> Iterator[list[str]]:
        # A new generator per pass: the file is opened here and closed when the
        # pass ends, is closed early, or the generator is collected.
        with self.path.open(encoding="utf-8") as file:
            lines = (line.rstrip("\n") for line in file)
            for chunk in batched(lines, self.chunk_size, strict=False):
                yield list(chunk)
