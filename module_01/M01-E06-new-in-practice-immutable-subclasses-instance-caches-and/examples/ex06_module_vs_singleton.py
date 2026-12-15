"""A module-level instance is the simplest "singleton"."""

import functools
from typing import ClassVar


class Catalog:
    """Singleton through __new__ (anti-pattern)."""

    _instance: ClassVar[Catalog | None] = None

    def __new__(cls) -> Catalog:
        if cls._instance is None:
            cls._instance = object.__new__(cls)
        return cls._instance

    def __init__(self) -> None:
        self.tools: list[str] = []          # runs again at every Catalog() call


Catalog().tools.append("search")
print(Catalog().tools)                      # -> []


class ToolCatalog:
    """An ordinary class: one instance is created where the program needs it."""

    def __init__(self) -> None:
        self.tools: list[str] = []


catalog = ToolCatalog()                     # module level: importers share it


@functools.cache
def get_catalog() -> ToolCatalog:
    """Lazy variant: created on the first call, then reused."""
    return ToolCatalog()


get_catalog().tools.append("search")
print(get_catalog().tools)                  # -> ['search']
print(get_catalog() is get_catalog())       # -> True
