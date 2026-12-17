"""Embedding arithmetic with a cosine helper (REFERENCE SOLUTION)."""

import math
from collections.abc import Iterable, Iterator


class Embedding:
    """An immutable, fixed-length vector of floats."""

    def __init__(self, values: Iterable[float]) -> None:
        self._values = tuple(float(v) for v in values)
        if not self._values:
            raise ValueError("an embedding needs at least one value")

    # [start:core]
    def __repr__(self) -> str:
        return f"Embedding({list(self._values)!r})"

    def __len__(self) -> int:
        return len(self._values)

    def __iter__(self) -> Iterator[float]:
        return iter(self._values)

    def __getitem__(self, index: int) -> float:
        return self._values[index]

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Embedding):
            return NotImplemented
        return self._values == other._values

    def __hash__(self) -> int:
        return hash(self._values)

    def _check_same_size(self, other: Embedding) -> None:
        if len(other) != len(self):
            raise ValueError(f"dimension mismatch: {len(self)} vs {len(other)}")

    def __add__(self, other: object) -> Embedding:
        if not isinstance(other, Embedding):
            return NotImplemented
        self._check_same_size(other)
        return Embedding(a + b for a, b in zip(self, other, strict=True))

    def __radd__(self, other: object) -> Embedding:
        if isinstance(other, int) and other == 0:  # lets sum() start from 0
            return self
        return NotImplemented

    def __sub__(self, other: object) -> Embedding:
        if not isinstance(other, Embedding):
            return NotImplemented
        self._check_same_size(other)
        return Embedding(a - b for a, b in zip(self, other, strict=True))

    def __mul__(self, factor: object) -> Embedding:
        if isinstance(factor, bool) or not isinstance(factor, int | float):
            return NotImplemented
        return Embedding(v * factor for v in self)

    __rmul__ = __mul__

    def __truediv__(self, divisor: object) -> Embedding:
        if isinstance(divisor, bool) or not isinstance(divisor, int | float):
            return NotImplemented
        return Embedding(v / divisor for v in self)

    def norm(self) -> float:
        return math.sqrt(sum(v * v for v in self))

    def cosine(self, other: Embedding) -> float:
        """Cosine similarity in [-1, 1]."""
        self._check_same_size(other)
        norms = self.norm() * other.norm()
        if norms == 0:
            raise ValueError("cosine is undefined for a zero vector")
        return sum(a * b for a, b in zip(self, other, strict=True)) / norms
    # [end:core]


def centroid(embeddings: Iterable[Embedding]) -> Embedding:
    """The average of ``embeddings``."""
    items = list(embeddings)
    if not items:
        raise ValueError("cannot average zero embeddings")
    # start=items[0]: the result is an Embedding even for the type checker
    return sum(items[1:], start=items[0]) / len(items)
