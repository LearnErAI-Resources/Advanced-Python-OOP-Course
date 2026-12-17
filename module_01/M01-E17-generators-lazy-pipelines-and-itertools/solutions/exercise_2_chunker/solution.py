"""A document chunker for a RAG index (REFERENCE SOLUTION)."""

from collections.abc import Iterable, Iterator


class Chunk:
    """A piece of a document, ready to be embedded."""

    def __init__(self, doc_id: str, index: int, start_word: int, text: str) -> None:
        self.doc_id, self.index = doc_id, index
        self.start_word, self.text = start_word, text

    def __repr__(self) -> str:
        return f"Chunk({self.doc_id!r}, {self.index}, {self.start_word}, {self.text!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Chunk):
            return NotImplemented
        return vars(self) == vars(other)


# [start:core]
def chunk_document(doc_id: str, text: str, *, max_words: int,
                   overlap: int) -> Iterator[Chunk]:
    """Yield chunks of at most ``max_words`` words; neighbors share ``overlap``."""
    if max_words < 1 or not 0 <= overlap < max_words:
        raise ValueError("need max_words >= 1 and 0 <= overlap < max_words")
    words = text.split()
    step = max_words - overlap
    for index, start in enumerate(range(0, len(words), step)):
        yield Chunk(doc_id, index, start, " ".join(words[start:start + max_words]))
        if start + max_words >= len(words):  # the last chunk reached the end
            return


def chunk_corpus(documents: Iterable[tuple[str, str]], *, max_words: int,
                 overlap: int) -> Iterator[Chunk]:
    """Chunk a stream of (doc_id, text) pairs lazily, document by document."""
    for doc_id, text in documents:
        yield from chunk_document(doc_id, text, max_words=max_words, overlap=overlap)
# [end:core]
