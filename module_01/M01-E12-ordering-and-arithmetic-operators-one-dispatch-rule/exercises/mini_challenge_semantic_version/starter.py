"""A semantic version, first attempt (to fix)."""

from functools import total_ordering


@total_ordering
class SemanticVersion:
    """MAJOR.MINOR.PATCH, such as 1.10.0."""

    def __init__(self, major: int, minor: int, patch: int) -> None:
        self.major, self.minor, self.patch = major, minor, patch

    @classmethod
    def parse(cls, text: str) -> SemanticVersion:
        """Read "1.10.0" or "v1.10.0"."""
        raise NotImplementedError

    def __str__(self) -> str:
        return f"{self.major}.{self.minor}.{self.patch}"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SemanticVersion):
            return NotImplemented
        return str(self) == str(other)

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, SemanticVersion):
            return NotImplemented
        return str(self) < str(other)            # compares the texts
