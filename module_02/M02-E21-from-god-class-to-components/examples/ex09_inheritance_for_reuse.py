"""Inheritance for code reuse and a static-only class (anti-patterns), then functions."""

from legacy_ingest import CsvHelpers, IngestManager

manager = IngestManager.__new__(IngestManager)
print(isinstance(manager, CsvHelpers))     # -> True
print(manager.quote('say "hi"'))           # -> "say ""hi"""
print([name for name in vars(CsvHelpers) if not name.startswith("_")])  # -> ['split_line', 'to_number', 'quote']


def split_line(line: str) -> list[str]:    # a plain function, used by name
    return [value.strip() for value in line.split(",")]


print(split_line(" o1 , 12.50 "))          # -> ['o1', '12.50']
