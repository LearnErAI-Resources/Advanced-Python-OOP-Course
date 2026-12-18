"""A reader that holds an open file: explicit close(), finalizer as a safety net."""

import io
import weakref
from collections.abc import Iterator
from typing import TextIO


class LineStream:
    """Reads lines from an already open text stream (a file, a socket...).

    One pass only: the stream is consumed. Call close() when done.
    """

    def __init__(self, stream: TextIO) -> None:
        self._stream = stream
        self._finalizer = weakref.finalize(self, stream.close)  # not self.close

    def __iter__(self) -> Iterator[str]:
        for line in self._stream:
            yield line.rstrip("\n")

    def close(self) -> None:
        self._finalizer()

    def is_closed(self) -> bool:
        return not self._finalizer.alive


stream = io.StringIO("id,amount\no1,12.5\n")   # stands in for an open file
reader = LineStream(stream)
print(list(reader))                  # -> ['id,amount', 'o1,12.5']
reader.close()
print(reader.is_closed(), stream.closed)   # -> True True
