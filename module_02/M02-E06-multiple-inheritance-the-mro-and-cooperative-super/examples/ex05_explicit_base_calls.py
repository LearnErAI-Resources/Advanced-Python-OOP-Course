"""Calling each base by name runs the shared base twice (anti-pattern)."""


class Step:
    def __init__(self) -> None:
        self.setups = getattr(self, "setups", 0) + 1   # counts how often it runs


class Validate(Step):
    def __init__(self) -> None:
        Step.__init__(self)
        self.rules = ["id is required"]


class Deduplicate(Step):
    def __init__(self) -> None:
        Step.__init__(self)
        self.seen: set[str] = set()


class Clean(Validate, Deduplicate):
    def __init__(self) -> None:
        Validate.__init__(self)
        Deduplicate.__init__(self)        # Step.__init__ runs a second time


print(Clean().setups)                     # -> 2
