"""functools.cached_property: computed on first access, then stored on the instance."""

from collections import Counter
from functools import cached_property


class Corpus:
    def __init__(self, documents: list[str]) -> None:
        self._documents = tuple(documents)   # immutable snapshot: the cache stays valid
        self.computations = 0

    @cached_property
    def vocabulary(self) -> Counter[str]:
        self.computations += 1               # stands for an expensive pass over the data
        return Counter(word for doc in self._documents for word in doc.split())


corpus = Corpus(["the cat", "the dog"])
print(corpus.vocabulary["the"], corpus.computations)  # -> 2 1
print(corpus.vocabulary["dog"], corpus.computations)  # -> 1 1
print("vocabulary" in vars(corpus))                   # -> True
del corpus.vocabulary                    # clears the cached value
print(corpus.vocabulary["cat"], corpus.computations)  # -> 1 2
corpus.vocabulary = Counter()            # allowed: cached_property has no setter guard
print(len(corpus.vocabulary))                         # -> 0
