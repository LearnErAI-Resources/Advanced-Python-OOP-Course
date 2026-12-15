"""A class is an object: it can be named, passed around and inspected."""


class IngestionStep:
    """One step of an ingest pipeline."""

    kind = "transform"                   # class attribute

    def __init__(self, name: str) -> None:
        self.name = name                 # instance attribute


print(type(IngestionStep).__name__)      # -> type

step_class = IngestionStep               # a second name for the class object
step = step_class("dedupe")              # calling the class creates an instance
print(type(step) is IngestionStep)       # -> True
print(step.name, step.kind)              # -> dedupe transform
