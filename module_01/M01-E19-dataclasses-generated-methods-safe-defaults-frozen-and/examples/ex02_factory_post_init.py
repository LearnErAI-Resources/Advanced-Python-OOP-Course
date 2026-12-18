"""default_factory gives each instance its own list; __post_init__ validates."""

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class LoadJob:
    source: str
    batch_size: int = 500
    errors: list[str] = field(default_factory=list)   # a new list per instance

    def __post_init__(self) -> None:                   # runs after __init__
        if self.batch_size < 1:
            raise ValueError(f"batch_size must be >= 1, got {self.batch_size}")


first, second = LoadJob(source="a.csv"), LoadJob(source="b.csv")
first.errors.append("row 4: missing id")
print(second.errors)                       # -> []

try:
    LoadJob(source="c.csv", batch_size=0)
except ValueError as error:
    print(error)                           # -> batch_size must be >= 1, got 0

try:
    @dataclass
    class Broken:
        errors: list[str] = []             # the mutable default trap, refused
except ValueError as error:
    print(error)  # -> mutable default <class 'list'> for field errors is not allowed: use default_factory
