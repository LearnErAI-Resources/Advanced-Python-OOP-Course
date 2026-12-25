"""Raise every failure of a batch at once; handle one kind with except*."""


class RecordError(Exception):
    pass


def validate_all(lines: list[str]) -> list[float]:
    amounts, errors = [], []
    for number, text in enumerate(lines, start=1):
        try:
            amounts.append(float(text))
        except ValueError:
            errors.append(RecordError(f"line {number}: bad amount {text!r}"))
    if errors:
        raise ExceptionGroup(f"{len(errors)} invalid records", errors)
    return amounts


try:
    validate_all(["1.0", "x", "2.0", "y"])
except* RecordError as group:
    print(group.message)                                 # -> 2 invalid records
    print(group.exceptions[1])                           # -> line 4: bad amount 'y'

try:
    try:
        raise ExceptionGroup("batch", [RecordError("line 1: bad"), TypeError("a bug")])
    except* RecordError as group:
        print("handled", len(group.exceptions))          # -> handled 1
except ExceptionGroup as rest:                           # the rest propagates
    print(rest.exceptions)                               # -> (TypeError('a bug'),)
