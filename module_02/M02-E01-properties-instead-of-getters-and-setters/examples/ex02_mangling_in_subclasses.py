"""A subclass cannot reach its base class's __attributes by their short name."""


class Reader:
    def __init__(self) -> None:
        self.__position = 0              # stored as _Reader__position

    def advance(self) -> int:
        self.__position += 1
        return self.__position


class PeekingReader(Reader):
    def peek(self) -> int:
        return self.__position           # compiled as self._PeekingReader__position


reader = PeekingReader()
print(reader.advance())                  # -> 1
try:
    reader.peek()
except AttributeError as error:
    print(error)  # -> 'PeekingReader' object has no attribute '_PeekingReader__position'
