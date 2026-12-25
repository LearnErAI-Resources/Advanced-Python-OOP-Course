"""ExitStack: a number of resources known only at run time, released in reverse."""

from contextlib import ExitStack
from typing import Self


class Source:
    """Stands for a file or a connection; prints when it is opened and closed."""

    def __init__(self, name: str, *, broken: bool = False) -> None:
        self.name = name
        self.broken = broken

    def __enter__(self) -> Self:
        if self.broken:
            raise OSError(f"cannot open {self.name}")
        print("open", self.name)
        return self

    def __exit__(self, *exc_info: object) -> None:
        print("close", self.name)


# [start:stack]
def read_all(names: list[str], broken: str = "") -> None:
    with ExitStack() as stack:
        sources = [stack.enter_context(Source(name, broken=name == broken))
                   for name in names]
        stack.callback(print, "run report written")   # ordinary cleanup, registered too
        print("reading", len(sources), "sources")


read_all(["orders", "refunds"])
try:
    read_all(["orders", "refunds", "customers"], broken="customers")
except OSError as error:
    print(error)                                       # -> cannot open customers
# [end:stack]


# [start:pop_all]
class Workspace:
    """Acquires every source in __enter__, or none of them."""

    def __init__(self, names: list[str], broken: str = "") -> None:
        self._names, self._broken = names, broken
        self._stack = ExitStack()

    def __enter__(self) -> Self:
        with ExitStack() as stack:                     # closes what is open if one fails
            for name in self._names:
                stack.enter_context(Source(name, broken=name == self._broken))
            self._stack = stack.pop_all()              # all succeeded: keep them open
        return self

    def __exit__(self, *exc_info: object) -> None:
        self._stack.close()


try:
    with Workspace(["orders", "refunds", "customers"], broken="customers"):
        print("never reached")
except OSError as error:
    print("workspace not opened:", error)  # -> workspace not opened: cannot open customers
# [end:pop_all]
