"""Three kinds of failure, three different reactions."""

from collections.abc import Callable

SOURCES = {"orders": "12.5\n3.0"}


def parse_amount(text: str) -> float:
    """Invalid input: refused at the boundary."""
    amount = float(text)
    if amount < 0:
        raise ValueError(f"amount must not be negative: {amount}")
    return amount


def read_source(name: str) -> str:
    """Expected operational failure: a source may be missing."""
    return SOURCES[name]


def total(amounts: list[float]) -> float:
    return sum(amounts)


def failure_of(call: Callable[[], object]) -> str:
    """Demo helper: names the exception a call raises (never do this in real code)."""
    try:
        call()
    except Exception as error:
        return type(error).__name__
    return "no error"


print(failure_of(lambda: parse_amount("-4")))        # -> ValueError
print(failure_of(lambda: read_source("refunds")))    # -> KeyError
print(failure_of(lambda: total(None)))               # -> TypeError
