"""An iterable creates iterators; an iterator holds a position and runs out."""


class BackoffSchedule:
    """Iterable: the delays before each retry of an API call (1, 2, 4... s)."""

    def __init__(self, first_delay: float, attempts: int) -> None:
        self.first_delay, self.attempts = first_delay, attempts

    def __iter__(self) -> "BackoffIterator":
        return BackoffIterator(self.first_delay, self.attempts)  # a fresh one


class BackoffIterator:
    """Iterator: remembers where it is, and is exhausted after one pass."""

    def __init__(self, delay: float, remaining: int) -> None:
        self.delay, self.remaining = delay, remaining

    def __iter__(self) -> "BackoffIterator":
        return self

    def __next__(self) -> float:
        if self.remaining == 0:
            raise StopIteration
        current = self.delay
        self.delay, self.remaining = self.delay * 2, self.remaining - 1
        return current


schedule = BackoffSchedule(1.0, attempts=3)
print(list(schedule), list(schedule))     # -> [1.0, 2.0, 4.0] [1.0, 2.0, 4.0]

iterator = iter(schedule)
print(list(iterator), list(iterator))     # -> [1.0, 2.0, 4.0] []
