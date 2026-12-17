"""Arithmetic on a float subclass returns float, unless the subclass redefines it."""

from typing import Self


class Percentage(float):
    """A fraction in [0, 1]."""

    def __new__(cls, value: float) -> Self:
        if not 0 <= value <= 1:
            raise ValueError(f"percentage out of range: {value!r}")
        return float.__new__(cls, value)


print(type(Percentage(0.2) + Percentage(0.3)).__name__)  # -> float


class Share(Percentage):
    """A percentage whose sums are capped at 100%."""

    def __add__(self, other: object) -> Self:
        if not isinstance(other, int | float):
            return NotImplemented
        total = float.__add__(self, float(other))   # plain float arithmetic
        return type(self)(min(total, 1.0))          # __new__ validates again

    __radd__ = __add__


print(Share(0.7) + Share(0.6))                      # -> 1.0
print(type(Share(0.7) + 0.1).__name__)              # -> Share
print(type(0.1 + Share(0.7)).__name__)              # -> Share
