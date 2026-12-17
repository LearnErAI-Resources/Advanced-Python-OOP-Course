"""A semantic version that parses, sorts, hashes and prints."""

import re
from functools import total_ordering
from typing import Self

_VERSION = re.compile(r"v?(\d+)\.(\d+)\.(\d+)")


@total_ordering
class SemanticVersion:
    """MAJOR.MINOR.PATCH, compared numerically: 1.10.0 > 1.9.3."""

    def __init__(self, major: int, minor: int, patch: int) -> None:
        if min(major, minor, patch) < 0:
            raise ValueError("version numbers cannot be negative")
        self.major, self.minor, self.patch = major, minor, patch

    @classmethod
    def parse(cls, text: str) -> Self:
        match = _VERSION.fullmatch(text.strip())
        if match is None:
            raise ValueError(f"not a semantic version: {text!r}")
        return cls(*(int(part) for part in match.groups()))

    def _parts(self) -> tuple[int, int, int]:
        return (self.major, self.minor, self.patch)

    def __repr__(self) -> str:
        return f"SemanticVersion({self.major}, {self.minor}, {self.patch})"

    def __str__(self) -> str:
        return ".".join(str(part) for part in self._parts())

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SemanticVersion):
            return NotImplemented
        return self._parts() == other._parts()

    def __hash__(self) -> int:
        return hash(self._parts())

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, SemanticVersion):
            return NotImplemented
        return self._parts() < other._parts()
