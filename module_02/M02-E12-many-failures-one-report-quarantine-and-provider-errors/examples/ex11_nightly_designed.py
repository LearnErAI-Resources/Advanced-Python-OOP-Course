"""The same run with designed errors: translated once, caught once, reported once."""

# [start:errors]
from collections.abc import Callable

SOURCES = {                                   # simulated files, kept in memory
    "orders": "id,amount\n1,12.5\n2,3.0\n",
    "refunds": "id,amount\n7,abc\n",
}

Row = dict[str, float]


class IngestError(Exception):
    """Root of the expected ingest failures."""


class SourceError(IngestError):
    def __init__(self, source: str, reason: str) -> None:
        super().__init__(f"source {source!r}: {reason}")
        self.source = source


class RecordError(IngestError):
    def __init__(self, line: int, reason: str) -> None:
        super().__init__(f"line {line}: {reason}")
        self.line = line
# [end:errors]


# [start:load]
def load_source(name: str) -> list[Row]:
    """The boundary with the storage: low-level errors become domain errors."""
    try:
        text = SOURCES[name]
    except KeyError as error:
        raise SourceError(name, "not found") from error
    rows = []
    for line_number, line in enumerate(text.strip().splitlines()[1:], start=2):
        try:
            order_id, amount = line.split(",")
            rows.append({"id": int(order_id), "amount": float(amount)})
        except ValueError as error:
            record_error = RecordError(line_number, f"bad values in {line!r}")
            record_error.add_note(f"in source {name!r}")
            raise record_error from error
    return rows
# [end:load]


# [start:run]
class NightlyRun:
    """The run's boundary: expected failures are reported once, bugs propagate."""

    def __init__(self, *, load: Callable[[str], list[Row]],
                 report: Callable[[str], None]) -> None:
        self._load = load
        self._report = report

    def run(self, names: list[str]) -> tuple[int, int]:
        loaded = failed = 0
        for name in names:
            try:
                rows = self._load(name)
            except IngestError as error:          # expected: report, go on
                self._report(f"{name}: {error}")
                failed += 1
                continue
            loaded += sum(1 for row in rows if row["amount"] > 0)   # outside the try
        return loaded, failed
# [end:run]


# [start:demo]
messages: list[str] = []
nightly = NightlyRun(load=load_source, report=messages.append)
print(nightly.run(["orders", "refunds", "customers"]))   # -> (2, 2)
print(messages[0])          # -> refunds: line 2: bad values in '7,abc'
print(messages[1])          # -> customers: source 'customers': not found


def buggy_load(name: str) -> list[Row]:
    return [{"id": 1, "amout": 5.0}]                       # a typo: a bug


try:
    NightlyRun(load=buggy_load, report=messages.append).run(["orders"])
except KeyError as error:
    print("bug surfaced:", error, len(messages))           # -> bug surfaced: 'amount' 2
# [end:demo]
