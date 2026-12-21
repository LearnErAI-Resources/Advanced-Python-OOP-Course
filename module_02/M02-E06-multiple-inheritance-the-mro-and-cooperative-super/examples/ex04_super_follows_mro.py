"""super() calls the next class in the MRO of type(self), not the parent."""

from typing import override


class Step:
    def describe(self) -> list[str]:
        return ["Step"]


class Validate(Step):
    @override
    def describe(self) -> list[str]:
        return ["Validate", *super().describe()]   # next after Validate


class Deduplicate(Step):
    @override
    def describe(self) -> list[str]:
        return ["Deduplicate", *super().describe()]


class Clean(Validate, Deduplicate):
    @override
    def describe(self) -> list[str]:
        return ["Clean", *super().describe()]


print(Clean().describe())      # -> ['Clean', 'Validate', 'Deduplicate', 'Step']
print(Validate().describe())   # -> ['Validate', 'Step']
