"""Build the object from data; do the I/O in a function next to the class."""

import tempfile
from collections.abc import Iterable
from pathlib import Path


class Vocabulary:
    """Token -> id mapping, built from tokens: no file needed to create one."""

    def __init__(self, tokens: Iterable[str]) -> None:
        unique = dict.fromkeys(tokens)            # keeps first-seen order
        self.ids = {token: i for i, token in enumerate(unique)}


def load_vocabulary(path: Path) -> Vocabulary:
    """Read a whitespace-separated token file. The I/O lives here."""
    return Vocabulary(path.read_text(encoding="utf-8").split())


print(Vocabulary(["the", "cat", "the"]).ids)     # -> {'the': 0, 'cat': 1}

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "vocab.txt"
    path.write_text("hello world hello", encoding="utf-8")
    print(load_vocabulary(path).ids)             # -> {'hello': 0, 'world': 1}
