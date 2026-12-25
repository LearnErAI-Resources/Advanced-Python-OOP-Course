"""Injection says who builds the collaborator; inversion says who owns the contract."""

from collections.abc import Callable


class ListOutbox:
    """A low-level detail: where published lines end up."""

    def __init__(self) -> None:
        self.sent: list[str] = []

    def publish(self, text: str) -> None:
        self.sent.append(text)


class InjectedReport:                       # injected, but tied to one concrete class
    def __init__(self, *, outbox: ListOutbox) -> None:
        self._outbox = outbox

    def send(self, total: float) -> None:
        self._outbox.publish(f"total={total:.2f}")


Publish = Callable[[str], None]             # the report states what it needs


class InvertedReport:                       # any function with this shape fits
    def __init__(self, *, publish: Publish) -> None:
        self._publish = publish

    def send(self, total: float) -> None:
        self._publish(f"total={total:.2f}")


outbox = ListOutbox()
lines: list[str] = []
InjectedReport(outbox=outbox).send(20.0)
InvertedReport(publish=lines.append).send(7.5)    # a list's append method fits
print(outbox.sent, lines)                         # -> ['total=20.00'] ['total=7.50']
