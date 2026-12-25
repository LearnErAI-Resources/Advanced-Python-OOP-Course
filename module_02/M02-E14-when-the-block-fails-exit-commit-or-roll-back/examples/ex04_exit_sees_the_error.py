"""What __exit__ receives, and what happens when __exit__ itself raises."""

from types import TracebackType
from typing import Self


class Inspect:
    def __enter__(self) -> Self:
        return self

    def __exit__(self, exc_type: type[BaseException] | None,
                 exc: BaseException | None, tb: TracebackType | None) -> None:
        print(exc_type, exc, tb is not None)


with Inspect():                               # -> None None False
    pass

try:
    with Inspect():   # -> <class 'ValueError'> invalid literal for int() with base 10: 'ten' True
        int("ten")
except ValueError:
    print("the ValueError propagated")        # -> the ValueError propagated


class FragileCleanup:
    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc_info: object) -> None:
        raise OSError("cleanup failed")       # replaces the body's exception


try:
    with FragileCleanup():
        int("ten")
except OSError as error:
    print(repr(error))                        # -> OSError('cleanup failed')
    print(type(error.__context__).__name__)   # -> ValueError
