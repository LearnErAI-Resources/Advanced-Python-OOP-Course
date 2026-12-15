"""`Class(...)` runs two steps: `__new__` creates, `__init__` initializes."""

from typing import Self


class TracedStep:
    def __new__(cls, name: str) -> Self:
        print(f"__new__({cls.__name__}, {name!r})")  # -> __new__(TracedStep, 'dedupe')
        return object.__new__(cls)                   # a new, empty instance

    def __init__(self, name: str) -> None:
        print(f"__init__: {vars(self)}")             # -> __init__: {}
        self.name = name                             # fill the instance


step = TracedStep("dedupe")
print(vars(step))                                    # -> {'name': 'dedupe'}
