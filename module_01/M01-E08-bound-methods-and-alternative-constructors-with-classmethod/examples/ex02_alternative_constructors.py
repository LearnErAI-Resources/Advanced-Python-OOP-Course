"""@classmethod alternative constructors: several ways in, one __init__."""

import tempfile
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Self


class Vocabulary:
    """Token -> id mapping, built from tokens."""

    def __init__(self, tokens: Iterable[str]) -> None:
        self.ids = {token: i for i, token in enumerate(dict.fromkeys(tokens))}

    @classmethod
    def from_file(cls, path: Path) -> Self:
        """Read whitespace-separated tokens; the I/O stays out of __init__."""
        return cls(path.read_text(encoding="utf-8").split())

    @classmethod
    def from_counts(cls, counts: Mapping[str, int], *, min_count: int = 1) -> Self:
        """Keep tokens seen at least ``min_count`` times, most frequent first."""
        kept = [token for token, n in counts.items() if n >= min_count]
        return cls(sorted(kept, key=lambda token: -counts[token]))


frequent = Vocabulary.from_counts({"the": 9, "cat": 2, "zyx": 1}, min_count=2)
print(frequent.ids)                               # -> {'the': 0, 'cat': 1}

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "vocab.txt"
    path.write_text("hello world", encoding="utf-8")
    print(Vocabulary.from_file(path).ids)         # -> {'hello': 0, 'world': 1}
