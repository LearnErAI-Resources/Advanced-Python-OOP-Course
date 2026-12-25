"""A sink that writes straight to the target: a failure leaves a partial file (anti-pattern)."""

import tempfile
from collections.abc import Iterator
from pathlib import Path

from encoders import Encoder, Row, encode_json_lines


# [start:sink]
class FileSink:
    """Anti-pattern: opens the target in __init__; nothing settles the outcome."""

    def __init__(self, path: Path, encoder: Encoder) -> None:
        self._file = open(path, "wb")          # truncates yesterday's file at once
        self._encoder = encoder

    def write_many(self, rows: list[Row]) -> None:
        self._file.write(self._encoder(rows))

    def close(self) -> None:
        self._file.close()

    @property
    def closed(self) -> bool:
        return self._file.closed


def batches() -> Iterator[list[Row]]:
    yield [{"id": 1, "amount": 12.5}, {"id": 2, "amount": 3.0}]
    yield [{"id": 3, "amount": 8.0}]
    raise ValueError("line 7: amount is not a number")    # the third batch fails


def export(sink: FileSink) -> None:
    for batch in batches():
        sink.write_many(batch)
    sink.close()                               # skipped by the error
# [end:sink]


# [start:demo]
with tempfile.TemporaryDirectory() as folder:
    target = Path(folder) / "orders.jsonl"
    target.write_text('{"id": 0}\n' * 5)       # yesterday's complete export: 5 rows
    sink = FileSink(target, encode_json_lines)
    try:
        export(sink)
    except ValueError as error:
        print("export failed:", error)         # -> export failed: line 7: amount is not a number
    print(sink.closed)                         # -> False
    sink.close()                               # (so the folder can be removed)
    print(len(target.read_text().splitlines()))   # -> 3
# [end:demo]
