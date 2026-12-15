"""The value of an immutable object is fixed in __new__; __init__ is too late."""

from typing import Self


class BrokenPercentage(float):
    def __init__(self, value: float) -> None:     # anti-pattern
        self = value / 100  # noqa: F841 - rebinds a local name only


class Percentage(float):
    """A fraction in [0, 1], built from a percentage such as 85 or "85%"."""

    def __new__(cls, value: float | str) -> Self:
        fraction = float(str(value).strip().rstrip("%")) / 100
        if not 0 <= fraction <= 1:
            raise ValueError(f"percentage out of range: {value!r}")
        return float.__new__(cls, fraction)        # the value is set here


print(BrokenPercentage(85))                        # -> 85.0
print(Percentage("85%"), Percentage(12.5))         # -> 0.85 0.125
print(isinstance(Percentage(50), float))           # -> True
print(type(Percentage(50) * 2).__name__)           # -> float
