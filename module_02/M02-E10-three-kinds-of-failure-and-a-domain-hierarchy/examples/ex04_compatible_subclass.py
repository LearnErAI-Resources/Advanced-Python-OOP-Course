"""A domain error that is also a ValueError, for callers written before it existed."""


class IngestError(Exception):
    pass


class RecordError(IngestError, ValueError):    # compatibility, not the general rule
    def __init__(self, line: int, reason: str) -> None:
        super().__init__(f"line {line}: {reason}")
        self.line = line


def parse_amount(line: int, text: str) -> float:
    if not text:
        raise RecordError(line, "missing amount")
    return float(text)


def legacy_caller(text: str) -> str:            # written when parse_amount raised ValueError
    try:
        return f"{parse_amount(4, text):.2f}"
    except ValueError:
        return "skipped"


def new_caller(text: str) -> str:               # can now ask for the domain error
    try:
        return f"{parse_amount(4, text):.2f}"
    except RecordError as error:
        return f"quarantined line {error.line}"


print(legacy_caller(""), new_caller(""))        # -> skipped quarantined line 4
bases = [cls.__name__ for cls in RecordError.__mro__][1:4]
print(bases)                                    # -> ['IngestError', 'ValueError', 'Exception']
