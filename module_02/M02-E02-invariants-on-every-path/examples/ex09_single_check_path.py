"""One validation path, used by __init__, the setters and the multi-field update."""


class ChunkingPolicy:
    def __init__(self, max_words: int, overlap: int) -> None:
        self.resize(max_words, overlap)

    @staticmethod
    def _check(max_words: int, overlap: int) -> None:
        if not 0 <= overlap < max_words:
            raise ValueError(f"need 0 <= overlap < max_words, got {overlap}, {max_words}")

    def resize(self, max_words: int, overlap: int) -> None:
        self._check(max_words, overlap)          # validate first...
        self._max_words, self._overlap = max_words, overlap   # ...then assign

    @property
    def max_words(self) -> int:
        return self._max_words

    @max_words.setter
    def max_words(self, value: int) -> None:
        self.resize(value, self._overlap)

    @property
    def overlap(self) -> int:
        return self._overlap

    @overlap.setter
    def overlap(self, value: int) -> None:
        self.resize(self._max_words, value)


policy = ChunkingPolicy(max_words=200, overlap=50)
try:
    policy.overlap = 300
except ValueError as error:
    print(error)                 # -> need 0 <= overlap < max_words, got 300, 200
print(policy.max_words, policy.overlap)  # -> 200 50
try:
    policy.max_words = 40                # the old overlap (50) is too large
except ValueError:
    policy.resize(max_words=40, overlap=10)  # change both fields in one step
print(policy.max_words, policy.overlap)  # -> 40 10
