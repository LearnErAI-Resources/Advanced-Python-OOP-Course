"""Build with `cls(...)`, not with the class name, so subclasses get their type."""

from collections.abc import Iterable
from typing import Self


class Vocabulary:
    def __init__(self, tokens: Iterable[str]) -> None:
        self.ids = {token: i for i, token in enumerate(dict.fromkeys(tokens))}

    @classmethod
    def from_text_hardcoded(cls, text: str) -> Vocabulary:
        return Vocabulary(text.split())           # anti-pattern: ignores cls

    @classmethod
    def from_text(cls, text: str) -> Self:
        return cls(text.split())                  # cls is the class it was called on


class CoverageVocabulary(Vocabulary):
    def coverage(self, text: str) -> float:
        words = text.split()
        return sum(word in self.ids for word in words) / len(words)


wrong = CoverageVocabulary.from_text_hardcoded("the cat sat")
print(type(wrong).__name__)                       # -> Vocabulary
print(hasattr(wrong, "coverage"))                 # -> False

right = CoverageVocabulary.from_text("the cat sat")
print(type(right).__name__)                       # -> CoverageVocabulary
print(right.coverage("the dog sat"))              # -> 0.6666666666666666
