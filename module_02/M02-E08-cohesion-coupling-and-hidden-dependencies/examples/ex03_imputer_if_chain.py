"""Every new fill strategy means editing the class (anti-pattern)."""

import statistics


class Imputer:
    def __init__(self, strategy: str) -> None:
        self.strategy = strategy

    def fill(self, values: list[float | None]) -> list[float]:
        known = [value for value in values if value is not None]
        if self.strategy == "mean":
            replacement = statistics.fmean(known)
        elif self.strategy == "median":
            replacement = statistics.median(known)
        elif self.strategy == "zero":                 # one more branch per request
            replacement = 0.0
        else:
            raise ValueError(f"unknown strategy {self.strategy!r}")
        return [replacement if value is None else value for value in values]


print(Imputer("median").fill([1.0, None, 3.0, 10.0]))   # -> [1.0, 3.0, 3.0, 10.0]
