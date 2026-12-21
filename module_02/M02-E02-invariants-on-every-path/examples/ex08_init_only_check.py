"""Validation in __init__ only: any later assignment can break the invariant (anti-pattern)."""


class ChunkingPolicy:
    """Splits documents into chunks of max_words words, overlapping by overlap words."""

    def __init__(self, max_words: int, overlap: int) -> None:
        if not 0 <= overlap < max_words:
            raise ValueError("need 0 <= overlap < max_words")
        self.max_words = max_words
        self.overlap = overlap


policy = ChunkingPolicy(max_words=200, overlap=50)
policy.overlap = 300                     # accepted: nobody checks
step = policy.max_words - policy.overlap
print(step)                              # -> -100
