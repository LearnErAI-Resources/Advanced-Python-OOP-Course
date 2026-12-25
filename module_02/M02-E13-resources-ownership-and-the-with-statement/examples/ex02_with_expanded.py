"""What `with` calls, in which order, and what `as` receives."""

from collections.abc import Callable
from types import TracebackType
from typing import Any


# [start:traced]
class Traced:
    def __init__(self, name: str) -> None:
        self.name = name                       # configuration only
        print("init")

    def __enter__(self) -> str:
        print("enter")
        return f"handle of {self.name}"        # what `as` binds

    def __exit__(self, exc_type: type[BaseException] | None,
                 exc: BaseException | None, tb: TracebackType | None) -> None:
        print("exit, error:", exc_type.__name__ if exc_type else None)


with Traced("orders") as handle:
    print(handle)                              # -> handle of orders

try:
    with Traced("refunds"):
        raise ValueError("bad row")
except ValueError:
    print("propagated")                        # -> propagated
# [end:traced]


# [start:expansion]
def run_with(manager: Any, body: Callable[[Any], None]) -> None:
    """What `with manager as value: body(value)` does, simplified."""
    enter = type(manager).__enter__            # looked up on the type
    exit_ = type(manager).__exit__
    value = enter(manager)                     # if this raises, exit_ is never called
    try:
        body(value)
    except BaseException as error:
        if not exit_(manager, type(error), error, error.__traceback__):
            raise                              # propagates unless exit_ returns true
    else:
        exit_(manager, None, None, None)


run_with(Traced("customers"), print)           # -> handle of customers
# [end:expansion]
