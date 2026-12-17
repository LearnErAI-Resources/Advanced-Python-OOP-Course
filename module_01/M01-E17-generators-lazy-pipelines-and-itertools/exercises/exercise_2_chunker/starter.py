"""A document chunker for a RAG index (STARTER - contains bugs).

``mini_agent`` answers questions from a document index. Documents are split
into overlapping chunks of words before being embedded: the overlap keeps
sentences that straddle a boundary retrievable. Corpora are large, so chunking
must be lazy.
"""

from collections.abc import Iterable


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


def chunk_document(doc_id: str, text: str, max_words: int, overlap: int) -> list[Chunk]:
    words = text.split()
    chunks = []
    for index, start in enumerate(range(0, len(words), max_words)):
        text = " ".join(words[start:start + max_words])
        chunks.append(Chunk(doc_id, index, start, text))
    return chunks


def chunk_corpus(documents: Iterable[tuple[str, str]], max_words: int,
                 overlap: int) -> list[Chunk]:
    chunks = []
    for doc_id, text in documents:
        chunks += chunk_document(doc_id, text, max_words, overlap)
    return chunks
