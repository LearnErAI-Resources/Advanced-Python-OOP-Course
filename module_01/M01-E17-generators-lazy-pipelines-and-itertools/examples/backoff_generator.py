"""The backoff schedule again: a generator __iter__ replaces the iterator class."""

from collections.abc import Iterator


class BackoffSchedule:
    """Iterable: the delays before each retry of an API call (1, 2, 4... s)."""

    def __init__(self, first_delay: float, attempts: int) -> None:
        self.first_delay, self.attempts = first_delay, attempts

    def __iter__(self) -> Iterator[float]:
        delay = self.first_delay
        for _ in range(self.attempts):
            yield delay
            delay *= 2


schedule = BackoffSchedule(1.0, attempts=3)
print(list(schedule), list(schedule))     # -> [1.0, 2.0, 4.0] [1.0, 2.0, 4.0]

delays = iter(schedule)
print(type(delays).__name__)              # -> generator
print(list(delays), list(delays))         # -> [1.0, 2.0, 4.0] []
