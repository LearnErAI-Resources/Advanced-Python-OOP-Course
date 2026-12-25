"""`return True` in __exit__ hides a bug (anti-pattern), then the fix."""

from typing import Self


class QuietSession:
    """Anti-pattern: suppresses every exception "to be safe"."""

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc_info: object) -> bool:
        return True                           # a true value suppresses the exception


class Session:
    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc_info: object) -> None:
        return None                           # the exception, if any, propagates


def total(session: QuietSession | Session, rows: list[dict[str, float]]) -> float | None:
    with session:
        return sum(row["amount"] for row in rows)
    return None                               # reached only when an error was suppressed


rows = [{"amount": 12.5}, {"amont": 3.0}]     # a typo in the data: a KeyError
print(total(QuietSession(), rows))            # -> None
try:
    total(Session(), rows)
except KeyError as error:
    print("bug surfaced:", error)             # -> bug surfaced: 'amount'
