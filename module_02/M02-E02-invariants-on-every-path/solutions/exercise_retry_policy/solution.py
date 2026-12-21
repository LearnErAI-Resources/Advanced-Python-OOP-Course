"""A validated RetryPolicy (REFERENCE SOLUTION).

Only the settings and their invariants. Computing delays, backoff, jitter and
the retry loop itself are outside this exercise.
"""

import math


class RetryPolicy:
    """Retry settings of a remote call: how many retries, and the delay bounds."""

    def __init__(self, *, max_retries: int = 3, base_delay_s: float = 0.5,
                 max_delay_s: float = 30.0) -> None:
        self._check(max_retries, base_delay_s, max_delay_s)
        self._max_retries = max_retries
        self._base_delay_s = float(base_delay_s)
        self._max_delay_s = float(max_delay_s)

    def __repr__(self) -> str:
        return (f"RetryPolicy(max_retries={self._max_retries}, "
                f"base_delay_s={self._base_delay_s}, max_delay_s={self._max_delay_s})")

    # [start:core]
    @staticmethod
    def _check(max_retries: int, base_delay_s: float, max_delay_s: float) -> None:
        """Raise TypeError or ValueError unless the settings are valid together."""
        if isinstance(max_retries, bool) or not isinstance(max_retries, int):
            raise TypeError(f"max_retries must be an int, got {max_retries!r}")
        if max_retries < 0:
            raise ValueError(f"max_retries must be >= 0, got {max_retries}")
        delays = (("base_delay_s", base_delay_s), ("max_delay_s", max_delay_s))
        for name, value in delays:
            if isinstance(value, bool) or not isinstance(value, int | float):
                raise TypeError(f"{name} must be a number, got {value!r}")
            if math.isnan(value) or value < 0:
                raise ValueError(f"{name} must be >= 0, got {value}")
        if base_delay_s > max_delay_s:
            raise ValueError(f"base_delay_s ({base_delay_s}) exceeds "
                             f"max_delay_s ({max_delay_s})")

    @property
    def max_retries(self) -> int:
        return self._max_retries

    @max_retries.setter
    def max_retries(self, value: int) -> None:
        self._check(value, self._base_delay_s, self._max_delay_s)   # check first
        self._max_retries = value                                   # then assign

    @property
    def base_delay_s(self) -> float:
        return self._base_delay_s

    @base_delay_s.setter
    def base_delay_s(self, value: float) -> None:
        self._check(self._max_retries, value, self._max_delay_s)
        self._base_delay_s = float(value)

    @property
    def max_delay_s(self) -> float:
        return self._max_delay_s

    @max_delay_s.setter
    def max_delay_s(self, value: float) -> None:
        self._check(self._max_retries, self._base_delay_s, value)
        self._max_delay_s = float(value)
    # [end:core]
