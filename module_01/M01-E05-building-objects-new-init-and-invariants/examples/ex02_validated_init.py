"""__init__ checks its arguments, then establishes the invariant."""


class SplitRatios:
    """Train/validation/test fractions that are >= 0 and sum to 1."""

    def __init__(self, train: float, validation: float, test: float) -> None:
        parts = (train, validation, test)
        if not all(part >= 0 for part in parts):  # also rejects NaN
            raise ValueError(f"fractions must be >= 0, got {parts}")
        if abs(sum(parts) - 1.0) > 1e-9:
            raise ValueError(f"fractions must sum to 1, got {sum(parts):.2f}")
        self.train, self.validation, self.test = parts  # only after every check


ratios = SplitRatios(0.8, 0.1, 0.1)
print(ratios.train, ratios.test)          # -> 0.8 0.1

try:
    SplitRatios(0.8, 0.3, 0.1)
except ValueError as error:
    print(error)                          # -> fractions must sum to 1, got 1.20
