"""Deliberate change 2: the boundary catches what it can name; a bug goes through."""

from collections.abc import Callable
from decimal import Decimal


class IngestError(Exception):
    """Expected trouble: a source, a record, the configuration."""


def missing_source() -> None:
    raise IngestError("source 'orders.csv': cannot be read")


def buggy_conversion() -> None:
    Decimal("19.99") * "0.9"               # a rate loaded as text: a bug


def run_blanket(job: Callable[[], None]) -> int:   # the legacy boundary (anti-pattern)
    try:
        job()
    except Exception:
        return 2
    return 0


def run_named(job: Callable[[], None]) -> int:     # ingest v2's boundary
    try:
        job()
    except IngestError:
        return 2
    return 0


print(run_blanket(missing_source), run_blanket(buggy_conversion))  # -> 2 2
print(run_named(missing_source))           # -> 2
try:
    run_named(buggy_conversion)
except TypeError as error:
    print(type(error).__name__)            # -> TypeError
