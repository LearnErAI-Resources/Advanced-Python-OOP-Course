"""A sliding window over any iterable, in bounded memory."""

from collections import deque
from collections.abc import Iterable, Iterator


def sliding_window[T](items: Iterable[T], size: int) -> Iterator[tuple[T, ...]]:
    """Yield every run of ``size`` consecutive items: (1, 2), (2, 3), ..."""
    if size < 1:
        raise ValueError("size must be at least 1")
    window: deque[T] = deque(maxlen=size)  # old items fall off the left
    for item in items:
        window.append(item)
        if len(window) == size:
            yield tuple(window)
