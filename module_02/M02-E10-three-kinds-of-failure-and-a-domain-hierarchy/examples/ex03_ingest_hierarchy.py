"""A small domain hierarchy: one class per decision the caller makes."""


class IngestError(Exception):
    """Root of every ingest failure: catch it to handle them all."""


class SourceError(IngestError):
    """The whole source is unusable: skip it or stop the run."""

    def __init__(self, source: str, reason: str) -> None:
        super().__init__(f"source {source!r}: {reason}")
        self.source = source
        self.reason = reason


class RecordError(IngestError):
    """One record is invalid: set it aside and continue."""

    def __init__(self, line: int, reason: str) -> None:
        super().__init__(f"line {line}: {reason}")
        self.line = line
        self.reason = reason


missing = SourceError("refunds", "not found")
bad_row = RecordError(3, "missing amount")
print(isinstance(missing, IngestError), missing)   # -> True source 'refunds': not found
print(bad_row.line, bad_row)                       # -> 3 line 3: missing amount
