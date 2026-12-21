"""Replace a stateful logging mixin on sinks with composition (SOLUTION).

The library sinks are unchanged. Logging is a separate object, EventLog,
and LoggedSink wraps any sink and writes to a log it receives.
"""

import csv
import io
import json

Row = dict[str, object]


class CsvSink:
    """Library class: writes rows as CSV text in memory."""

    def __init__(self) -> None:
        self._buffer = io.StringIO()

    def write_many(self, rows: list[Row]) -> None:
        if rows:
            writer = csv.DictWriter(self._buffer, fieldnames=list(rows[0]),
                                    lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)

    def getvalue(self) -> str:
        return self._buffer.getvalue()


class JsonLinesSink:
    """Library class: writes rows as JSON Lines text in memory."""

    def __init__(self) -> None:
        self._buffer = io.StringIO()

    def write_many(self, rows: list[Row]) -> None:
        for row in rows:
            self._buffer.write(json.dumps(row) + "\n")

    def getvalue(self) -> str:
        return self._buffer.getvalue()


# [start:core]
class EventLog:
    """An in-memory, append-only list of events, shareable between objects."""

    def __init__(self) -> None:
        self._events: list[str] = []

    def record(self, event: str) -> None:
        self._events.append(event)

    @property
    def events(self) -> tuple[str, ...]:
        return tuple(self._events)


class LoggedSink:
    """Wraps any sink with write_many() and getvalue(), and logs each batch."""

    def __init__(self, sink: CsvSink | JsonLinesSink, log: EventLog, *,
                 name: str) -> None:
        self._sink = sink                         # has-a: where rows go
        self._log = log                           # has-a: possibly shared
        self._name = name

    def write_many(self, rows: list[Row]) -> None:
        self._sink.write_many(rows)
        self._log.record(f"{self._name}: wrote {len(rows)} rows")

    def getvalue(self) -> str:
        return self._sink.getvalue()
# [end:core]
