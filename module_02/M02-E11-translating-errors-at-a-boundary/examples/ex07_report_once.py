"""Inner layers raise; one boundary catches, decides and reports once."""

from collections.abc import Callable


class IngestError(Exception):
    pass


class RecordError(IngestError):
    pass


def parse_amount(line: int, text: str) -> float:
    try:
        return float(text)
    except ValueError as error:
        raise RecordError(f"line {line}: bad amount {text!r}") from error


def load_batch(lines: list[str]) -> list[float]:      # business logic: no try, no report
    return [parse_amount(number, text) for number, text in enumerate(lines, start=1)]


def run(lines: list[str], *, report: Callable[[str], None]) -> str:   # the boundary
    try:
        amounts = load_batch(lines)
    except IngestError as error:
        report(f"batch rejected: {error}")
        return "rejected"
    return f"loaded {sum(amounts)}"


messages: list[str] = []
print(run(["12.5", "3.0"], report=messages.append))   # -> loaded 15.5
print(run(["12.5", "abc"], report=messages.append))   # -> rejected
print(messages)                        # -> ["batch rejected: line 2: bad amount 'abc'"]
