"""Duration with alternative constructors."""

import re
from typing import Self

_PART = re.compile(r"(\d+(?:\.\d+)?)\s*([hms])")
_UNIT_SECONDS = {"h": 3600, "m": 60, "s": 1}


class Duration:
    """A non-negative length of time, stored in seconds."""

    def __init__(self, seconds: float) -> None:
        if seconds < 0:
            raise ValueError(f"a duration cannot be negative: {seconds}")
        self.seconds = float(seconds)

    @classmethod
    def from_seconds(cls, seconds: float) -> Self:
        return cls(seconds)

    @classmethod
    def from_string(cls, text: str) -> Self:
        """Parse "1h30m", "45s" or "2h 5m 10s"."""
        cleaned = text.strip().lower()
        parts = _PART.findall(cleaned)
        if not parts or _PART.sub("", cleaned).strip():
            raise ValueError(f"not a duration: {text!r}")
        return cls(sum(float(value) * _UNIT_SECONDS[unit] for value, unit in parts))


class Timeout(Duration):
    """A duration used as a time limit."""

    def is_exceeded(self, elapsed_s: float) -> bool:
        return elapsed_s > self.seconds
