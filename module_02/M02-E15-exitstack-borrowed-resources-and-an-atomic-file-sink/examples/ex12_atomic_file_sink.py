"""A sink that replaces the target only when the whole export succeeded."""

import os
import tempfile
from collections.abc import Iterator
from contextlib import suppress
from pathlib import Path
from types import TracebackType
from typing import IO, Self

from encoders import Encoder, Row, encode_json_lines


# [start:enter]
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
# [end:enter]

    # [start:exit]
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
    # [end:exit]


# [start:demo]
def batches(fail: bool) -> Iterator[list[Row]]:
    yield [{"id": 1, "amount": 12.5}, {"id": 2, "amount": 3.0}]
    yield [{"id": 3, "amount": 8.0}]
    if fail:
        raise ValueError("line 7: amount is not a number")


def export(target: Path, fail: bool) -> None:
    with AtomicFileSink(target, encode_json_lines) as sink:
        for batch in batches(fail):
            sink.write_many(batch)


with tempfile.TemporaryDirectory() as folder:
    target = Path(folder) / "orders.jsonl"
    target.write_text('{"id": 0}\n' * 5)       # yesterday's complete export: 5 rows
    try:
        export(target, fail=True)
    except ValueError as error:
        print("export failed:", error)         # -> export failed: line 7: amount is not a number
    print(len(target.read_text().splitlines()))   # -> 5
    export(target, fail=False)
    print(len(target.read_text().splitlines()))   # -> 3
    print([path.name for path in Path(folder).iterdir()])   # -> ['orders.jsonl']
# [end:demo]
