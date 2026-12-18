"""copy.replace() builds a modified copy of an immutable object; validation runs again."""

import copy
import dataclasses
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True, slots=True, kw_only=True)
class RetrySettings:
    attempts: int = 3
    backoff_s: float = 1.0

    def __post_init__(self) -> None:
        if self.attempts < 1:
            raise ValueError("attempts must be >= 1")


base = RetrySettings()
fast = copy.replace(base, backoff_s=0.1)
print(base)                                    # -> RetrySettings(attempts=3, backoff_s=1.0)
print(fast)                                    # -> RetrySettings(attempts=3, backoff_s=0.1)
print(dataclasses.replace(base, attempts=5).attempts)   # -> 5

try:
    copy.replace(base, attempts=0)             # __post_init__ checks the copy
except ValueError as error:
    print(error)                               # -> attempts must be >= 1

print(copy.replace(date(2026, 1, 31), day=1))  # -> 2026-01-01
