"""@contextmanager: cleanup after a bare `yield` is skipped (anti-pattern), then the fixes."""

from collections.abc import Callable, Iterator
from contextlib import AbstractContextManager, contextmanager

settings = {"strict": False}


# [start:restore]
@contextmanager
def strict_mode_naive() -> Iterator[None]:
    """Anti-pattern: the restore is skipped when the body raises."""
    settings["strict"] = True
    yield
    settings["strict"] = False


@contextmanager
def strict_mode() -> Iterator[None]:
    previous = settings["strict"]
    settings["strict"] = True
    try:
        yield                                 # the body's exception is raised here
    finally:
        settings["strict"] = previous         # runs on success and on error


def strict_after_failure(mode: Callable[[], AbstractContextManager[None]]) -> bool:
    settings["strict"] = False
    try:
        with mode():
            raise ValueError("bad row")
    except ValueError:
        pass
    return settings["strict"]


print(strict_after_failure(strict_mode_naive))  # -> True
print(strict_after_failure(strict_mode))        # -> False
# [end:restore]


# [start:settle]
@contextmanager
def staged(target: list[str]) -> Iterator[list[str]]:
    """Rows reach `target` only if the whole block succeeds."""
    staging: list[str] = []
    try:
        yield staging
    except BaseException:                     # also on Ctrl+C
        print("rolled back", len(staging), "rows")
        raise
    else:
        target.extend(staging)                # commit


table: list[str] = []
with staged(table) as rows:
    rows += ["order 1", "order 2"]
try:
    with staged(table) as rows:
        rows.append("order 3")
        raise ValueError("bad row")           # -> rolled back 1 rows
except ValueError:
    pass
print(table)                                  # -> ['order 1', 'order 2']
# [end:settle]
