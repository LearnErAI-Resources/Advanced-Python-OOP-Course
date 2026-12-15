"""weakref.finalize: a cleanup that runs at most once, and at exit at the latest."""

import weakref


def drop_table(name: str) -> None:
    print(f"drop {name}")


class TempTable:
    def __init__(self, name: str) -> None:
        self.name = name
        # The callback and its arguments must not reference self.
        self._finalizer = weakref.finalize(self, drop_table, name)

    def close(self) -> None:
        """Explicit cleanup; calling it again does nothing."""
        self._finalizer()

    def is_closed(self) -> bool:
        return not self._finalizer.alive


table = TempTable("staging_1")
table.close()                    # -> drop staging_1
table.close()                    # a finalizer runs at most once
print(table.is_closed())         # -> True

forgotten = TempTable("staging_2")
del forgotten                    # -> drop staging_2

kept = TempTable("staging_3")    # still alive at the end: dropped at exit
print("end of script")           # -> end of script
