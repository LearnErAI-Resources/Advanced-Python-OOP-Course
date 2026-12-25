"""Acquiring in __init__ (anti-pattern), then acquiring in __enter__."""

from typing import Self

OPEN: list[str] = []                          # stands for the handles the process holds


class EagerSession:
    """Anti-pattern: the constructor acquires."""

    def __init__(self, name: str) -> None:
        self.name = name
        OPEN.append(name)                     # acquired before anyone wrote `with`

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc_info: object) -> None:
        OPEN.remove(self.name)


class LazySession:
    """The constructor configures; __enter__ acquires, __exit__ releases."""

    def __init__(self, name: str) -> None:
        self.name = name

    def __enter__(self) -> Self:
        OPEN.append(self.name)
        return self

    def __exit__(self, *exc_info: object) -> None:
        OPEN.remove(self.name)


def run(session_type: type[EagerSession | LazySession], limit: str) -> None:
    session = session_type("warehouse")
    rows = int(limit)                         # fails before the `with` line
    with session:
        print("loading", rows)


def still_open_after_failure(session_type: type[EagerSession | LazySession]) -> list[str]:
    OPEN.clear()
    try:
        run(session_type, "ten")
    except ValueError as error:
        print(session_type.__name__, "failed:", error)
    return list(OPEN)


print(still_open_after_failure(EagerSession))     # -> ['warehouse']
print(still_open_after_failure(LazySession))      # -> []
