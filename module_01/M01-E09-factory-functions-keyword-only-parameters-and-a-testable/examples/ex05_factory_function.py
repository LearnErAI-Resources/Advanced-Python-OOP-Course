"""A factory function picks the class from data, through a lookup table."""


class Chunker:
    """Split a document into chunks for a RAG index."""

    def __init__(self, size: int) -> None:
        self.size = size

    def chunk(self, text: str) -> list[str]:
        raise NotImplementedError


class FixedChunker(Chunker):
    def chunk(self, text: str) -> list[str]:
        return [text[i:i + self.size] for i in range(0, len(text), self.size)]


class SentenceChunker(Chunker):
    def chunk(self, text: str) -> list[str]:
        sentences = [s.strip() + "." for s in text.split(".") if s.strip()]
        return [" ".join(sentences[i:i + self.size])
                for i in range(0, len(sentences), self.size)]


CHUNKERS: dict[str, type[Chunker]] = {"fixed": FixedChunker, "sentence": SentenceChunker}


def make_chunker(strategy: str, size: int) -> Chunker:
    """Return a chunker for ``strategy``; the table is the single source of truth."""
    chunker_class = CHUNKERS.get(strategy)
    if chunker_class is None:
        raise ValueError(f"unknown strategy {strategy!r}; known: {sorted(CHUNKERS)}")
    return chunker_class(size)


print(make_chunker("fixed", 4).chunk("abcdefghij"))   # -> ['abcd', 'efgh', 'ij']
print(make_chunker("sentence", 2).chunk("A. B. C."))  # -> ['A. B.', 'C.']
try:
    make_chunker("semantic", 3)
except ValueError as error:
    print(error)       # -> unknown strategy 'semantic'; known: ['fixed', 'sentence']
