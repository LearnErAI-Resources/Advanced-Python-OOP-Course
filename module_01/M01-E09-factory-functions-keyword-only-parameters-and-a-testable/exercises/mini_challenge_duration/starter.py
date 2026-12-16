"""A length of time with alternative constructors, first attempt (to fix)."""


class Duration:
    """A non-negative length of time, stored in seconds."""

    def __init__(self, seconds: float) -> None:
        self.seconds = float(seconds)            # negative values are accepted

    @classmethod
    def from_seconds(cls, seconds: float) -> Duration:
        return Duration(seconds)                 # a subclass gets a plain Duration

    @classmethod
    def from_string(cls, text: str) -> Duration:
        """Parse "1h30m", "45s" or "2h 5m 10s"."""
        raise NotImplementedError


class Timeout(Duration):
    """A duration used as a time limit."""

    def is_exceeded(self, elapsed_s: float) -> bool:
        return elapsed_s > self.seconds
