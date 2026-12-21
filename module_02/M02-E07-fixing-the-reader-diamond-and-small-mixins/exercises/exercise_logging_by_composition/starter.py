"""Replace a stateful logging mixin on sinks with composition (STARTER).

CsvSink and JsonLinesSink belong to a shared library: you may not edit them.
Today, logging is added by LoggingMixin, a mixin with state: its __init__
creates self.events. It works only in one base order, it overwrites any
attribute called "events" of the sink, and two sinks cannot share one log.

Your task: replace LoggingMixin and LoggedCsvSink with composition.

- EventLog() keeps events in order: record(event) appends a str, and the
  read-only property events returns them as a tuple.
- LoggedSink(sink, log, *, name) wraps any sink that has write_many(rows)
  and getvalue(). name is keyword-only.
- write_many(rows) forwards the rows to the sink, then records
  "<name>: wrote <n> rows" in the log. getvalue() returns the sink's value.
- LoggedSink does not inherit from any sink class, and it adds no attribute
  to the wrapped sink. One EventLog can be shared by several LoggedSinks.
"""

import csv
import io
import json
from typing import override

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


class LoggingMixin:
    """Stateful mixin (to replace): its __init__ must run for log() to work."""

    def __init__(self) -> None:
        super().__init__()
        self.events: list[str] = []

    def log(self, event: str) -> None:
        self.events.append(event)


class LoggedCsvSink(LoggingMixin, CsvSink):
    @override
    def write_many(self, rows: list[Row]) -> None:
        super().write_many(rows)
        self.log(f"csv: wrote {len(rows)} rows")
