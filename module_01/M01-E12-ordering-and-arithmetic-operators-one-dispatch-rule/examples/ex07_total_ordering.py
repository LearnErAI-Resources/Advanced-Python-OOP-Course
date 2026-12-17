"""functools.total_ordering derives <=, > and >= from __eq__ and __lt__."""

from functools import total_ordering


@total_ordering
class Severity:
    """A log level with a natural order."""

    LEVELS = ("debug", "info", "warning", "error")

    def __init__(self, name: str) -> None:
        if name not in self.LEVELS:
            raise ValueError(f"unknown level {name!r}")
        self.name = name

    def __repr__(self) -> str:
        return f"Severity({self.name!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Severity):
            return NotImplemented
        return self.name == other.name

    def __hash__(self) -> int:
        return hash(self.name)

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Severity):
            return NotImplemented
        return self.LEVELS.index(self.name) < self.LEVELS.index(other.name)


events = [Severity("error"), Severity("debug"), Severity("warning")]
print(sorted(events))         # -> [Severity('debug'), Severity('warning'), Severity('error')]
print(max(events))                                # -> Severity('error')
print(Severity("warning") >= Severity("info"))    # -> True
try:
    print(Severity("info") < "error")
except TypeError as error:
    print(error)   # -> '<' not supported between instances of 'Severity' and 'str'
