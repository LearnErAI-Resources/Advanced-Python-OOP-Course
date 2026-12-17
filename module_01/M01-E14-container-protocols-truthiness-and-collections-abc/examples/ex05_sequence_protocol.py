"""__len__ and __getitem__ give len(), indexing, slicing, iteration and `in`."""


class Tokens:
    def __init__(self, words: list[str]) -> None:
        self._words = list(words)

    def __repr__(self) -> str:
        return f"Tokens({self._words!r})"

    def __len__(self) -> int:
        return len(self._words)

    def __getitem__(self, index: int | slice) -> str | Tokens:
        if isinstance(index, slice):
            return Tokens(self._words[index])      # a slice keeps the type
        return self._words[index]                  # IndexError past the end


tokens = Tokens(["the", "cat", "sat"])
print(len(tokens), tokens[0], tokens[-1])          # -> 3 the sat
print(tokens[1:])                                  # -> Tokens(['cat', 'sat'])
print(list(tokens))                                # -> ['the', 'cat', 'sat']
print("cat" in tokens, "dog" in tokens)            # -> True False
