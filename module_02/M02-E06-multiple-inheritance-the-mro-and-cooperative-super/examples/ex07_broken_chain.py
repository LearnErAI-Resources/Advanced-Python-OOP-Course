"""One class that does not call super() silently cuts the chain."""

from typing import override


class Step:
    def describe(self) -> list[str]:
        return ["Step"]


class Validate(Step):
    @override
    def describe(self) -> list[str]:
        return ["Validate"]                      # forgets super().describe()


class Deduplicate(Step):
    @override
    def describe(self) -> list[str]:
        return ["Deduplicate", *super().describe()]


class Clean(Validate, Deduplicate):
    @override
    def describe(self) -> list[str]:
        return ["Clean", *super().describe()]


print(Clean().describe())                        # -> ['Clean', 'Validate']
