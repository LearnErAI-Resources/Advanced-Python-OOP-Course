"""The imputer is closed; the fill rule is the open part."""

import statistics
from collections.abc import Callable

FillRule = Callable[[list[float]], float]


class Imputer:
    def __init__(self, *, rule: FillRule) -> None:
        self._rule = rule                               # the axis that varies

    def fill(self, values: list[float | None]) -> list[float]:
        known = [value for value in values if value is not None]
        replacement = self._rule(known)
        return [replacement if value is None else value for value in values]


RULES: dict[str, FillRule] = {                          # chosen by name at the edge
    "mean": statistics.fmean,
    "median": statistics.median,
    "zero": lambda known: 0.0,
}

values = [1.0, None, 3.0, 10.0]
print(Imputer(rule=RULES["median"]).fill(values))      # -> [1.0, 3.0, 3.0, 10.0]
print(Imputer(rule=min).fill(values))                   # -> [1.0, 1.0, 3.0, 10.0]
