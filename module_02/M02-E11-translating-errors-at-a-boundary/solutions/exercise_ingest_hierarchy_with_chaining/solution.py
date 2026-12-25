"""An IngestError hierarchy with chaining (SOLUTION)."""

Order = dict[str, int | float]


# [start:errors]
class IngestError(Exception):
    """Root of every expected ingest failure."""


class SourceError(IngestError):
    """The whole source is unusable."""

    def __init__(self, source: str) -> None:
        super().__init__(f"source {source!r} unavailable")
        self.source = source


class RecordError(IngestError, ValueError):     # ValueError: for existing callers
    """One record is invalid."""

    def __init__(self, line: int, reason: str) -> None:
        super().__init__(f"line {line}: {reason}")
        self.line = line
        self.reason = reason
# [end:errors]


# [start:functions]
def read_source(sources: dict[str, str], name: str) -> str:
    try:
        return sources[name]
    except KeyError as error:
        raise SourceError(name) from error


def _number(line: int, field: str, text: str,
            kind: type[int] | type[float]) -> int | float:
    if not text.strip():
        raise RecordError(line, f"missing {field}")
    try:
        return kind(text)
    except ValueError as error:
        raise RecordError(line, f"{field} is not a number") from error


def parse_order(line: int, text: str) -> Order:
    fields = text.split(",")
    if len(fields) > 2:                            # a format change is not silent
        raise RecordError(line, f"expected 2 fields, got {len(fields)}")
    fields += ["", ""][len(fields):]               # absent fields become empty
    return {"id": _number(line, "id", fields[0], int),
            "amount": _number(line, "amount", fields[1], float)}


def read_and_parse(sources: dict[str, str], name: str) -> list[Order]:
    lines = read_source(sources, name).strip().splitlines()[1:]
    orders = []
    for number, text in enumerate(lines, start=2):
        try:
            orders.append(parse_order(number, text))
        except RecordError as error:
            error.add_note(f"in source {name!r}")    # context, same type
            raise
    return orders
# [end:functions]
