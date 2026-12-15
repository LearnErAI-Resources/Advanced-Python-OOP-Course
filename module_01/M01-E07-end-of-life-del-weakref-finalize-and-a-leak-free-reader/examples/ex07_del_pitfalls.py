"""__del__ runs when CPython frees the object, which is not when you `del` a name."""

import gc

gc.disable()  # make this demo deterministic: no automatic cycle collection


class TempTable:
    def __init__(self, name: str) -> None:
        self.name = name
        self.partner: TempTable | None = None

    def __del__(self) -> None:
        print(f"drop {self.name}")


table = TempTable("staging_1")
alias = table
del table                       # a name is gone, but `alias` keeps the object
print("after del table")        # -> after del table
del alias                       # -> drop staging_1

first, second = TempTable("staging_2"), TempTable("staging_3")
first.partner, second.partner = second, first   # a reference cycle
del first, second
print("cycle unreachable")      # -> cycle unreachable
# The order of finalization inside a cycle is not specified.
gc.collect()                    # -> drop staging_2
