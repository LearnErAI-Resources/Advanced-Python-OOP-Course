"""Default to a module function; use @staticmethod for a step of the class's interface."""

import re


def normalize_token(token: str) -> str:
    """Module function: useful anywhere, needs no class."""
    return re.sub(r"\W+", "", token.lower())


class Tokenizer:
    @staticmethod
    def split(text: str) -> list[str]:
        """A step of the algorithm that subclasses may replace."""
        return text.split()

    def tokenize(self, text: str) -> list[str]:
        return [normalize_token(part) for part in self.split(text)]


class CommaTokenizer(Tokenizer):
    @staticmethod
    def split(text: str) -> list[str]:
        return text.split(",")


print(Tokenizer().tokenize("Hello, World!"))       # -> ['hello', 'world']
print(CommaTokenizer().tokenize("a b,C!"))         # -> ['ab', 'c']
print(Tokenizer.split("x y"))                      # -> ['x', 'y']
print(normalize_token("Data-Lake!"))               # -> datalake
