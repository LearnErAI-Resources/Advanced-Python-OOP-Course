"""Embedding arithmetic with a cosine helper (STARTER - contains bugs).

``mini_agent`` retrieves documents by comparing embedding vectors. Teams
average embeddings into centroids and rank documents by cosine similarity.
This module stays pure Python; Module 4 measures when numpy is worth it.
"""

import math
from collections.abc import Iterable


class Embedding:
    """A fixed-length vector of floats."""

    def __init__(self, values: Iterable[float]) -> None:
        self.values = list(values)

    def __len__(self) -> int:
        return len(self.values)

    def __add__(self, other: Embedding) -> Embedding:
        return Embedding(a + b for a, b in zip(self.values, other.values))

    def __mul__(self, factor: float) -> Embedding:
        return Embedding(v * factor for v in self.values)

    def norm(self) -> float:
        return math.sqrt(sum(v * v for v in self.values))

    def cosine(self, other: Embedding) -> float:
        dot = sum(a * b for a, b in zip(self.values, other.values))
        return dot / (self.norm() * other.norm())


def centroid(embeddings: list[Embedding]) -> Embedding:
    """The average of ``embeddings``."""
    total = embeddings[0]
    for embedding in embeddings[1:]:
        total = total + embedding
    return total * (1 / len(embeddings))
