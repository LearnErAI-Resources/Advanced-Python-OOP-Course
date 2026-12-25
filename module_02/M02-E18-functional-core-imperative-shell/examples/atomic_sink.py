"""The AtomicFileSink and the JSON Lines encoder of earlier episodes, reused unchanged by ex12."""

import json
import os
import tempfile
from collections.abc import Callable
from contextlib import suppress
from pathlib import Path
from types import TracebackType
from typing import IO, Self

Row = dict[str, object]
Encoder = Callable[[list[Row]], bytes]


def encode_json_lines(rows: list[Row]) -> bytes:
    return "".join(json.dumps(row) + "\n" for row in rows).encode()


class AtomicFileSink:
    """Writes to a temporary file; os.replace() publishes it only on success."""

    def __init__(self, path: Path, encoder: Encoder) -> None:
        self._path = path                      # configuration only
        self._encoder = encoder
        self._file: IO[bytes] | None = None

    def __enter__(self) -> Self:
        if self._file is not None:
            raise ValueError("the sink is already open")
        self._file = tempfile.NamedTemporaryFile(           # same folder, same file system
            dir=self._path.parent, prefix=f".{self._path.name}.", suffix=".tmp",
            delete=False)
        return self

    def write_many(self, rows: list[Row]) -> None:
        if self._file is None:
            raise ValueError("write_many() is only allowed inside the with block")
        self._file.write(self._encoder(rows))

    def __exit__(self, exc_type: type[BaseException] | None,
                 exc: BaseException | None, tb: TracebackType | None) -> None:
        if self._file is None:
            return
        file, self._file = self._file, None
        temp = Path(file.name)
        replaced = False
        try:
            self._close(file, exc)
            if exc_type is None:
                os.replace(temp, self._path)   # the only write to the target
                replaced = True
        finally:
            if not replaced:
                with suppress(OSError):        # best effort: never replaces the error
                    temp.unlink()

    @staticmethod
    def _close(file: IO[bytes], exc: BaseException | None) -> None:
        try:
            file.close()
        except OSError as error:
            if exc is None:
                raise                          # no earlier failure: this one propagates
            exc.add_note(f"closing the temporary file also failed: {error}")
