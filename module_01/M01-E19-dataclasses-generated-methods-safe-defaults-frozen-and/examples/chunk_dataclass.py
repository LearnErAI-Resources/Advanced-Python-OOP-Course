"""Video example: the document chunk of a RAG chunker, written as a dataclass."""

import inspect
from dataclasses import dataclass


@dataclass
class Chunk:
    """A piece of a document, ready to be embedded."""

    doc_id: str
    index: int
    start_word: int
    text: str


chunk = Chunk("faq", 0, 0, "Refunds take five days")
print(inspect.signature(Chunk))  # -> (doc_id: str, index: int, start_word: int, text: str) -> None
print(chunk)  # -> Chunk(doc_id='faq', index=0, start_word=0, text='Refunds take five days')
print(chunk == Chunk("faq", 0, 0, "Refunds take five days"))  # -> True
print(chunk == ("faq", 0, 0, "Refunds take five days"))       # -> False

odd = Chunk("faq", "zero", 0, "No check")  # annotations are not checked at runtime
print(odd.index)                                               # -> zero
