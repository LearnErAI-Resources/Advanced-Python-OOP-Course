"""typing.override marks a method meant to replace a base method; type checkers verify it."""

from typing import override


class Sink:
    def write(self, row: dict[str, object]) -> str:
        return f"stored {row['id']}"


class AuditSink(Sink):
    @override
    def write(self, row: dict[str, object]) -> str:
        return "audited, " + super().write(row)  # extends the base method


class TypoSink(Sink):
    @override
    def wirte(self, row: dict[str, object]) -> str:   # typo: overrides nothing
        return "audited, " + super().write(row)


print(AuditSink().write({"id": 7}))          # -> audited, stored 7
print(TypoSink().write({"id": 8}))           # -> stored 8
print(getattr(AuditSink.write, "__override__", False))  # -> True
