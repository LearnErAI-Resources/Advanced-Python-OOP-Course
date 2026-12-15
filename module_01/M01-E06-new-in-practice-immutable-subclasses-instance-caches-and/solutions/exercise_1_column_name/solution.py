"""A normalized ColumnName(str) (REFERENCE SOLUTION)."""

import re
from typing import Self

_SEPARATORS = re.compile(r"[\W_]+")  # any run of non-word characters or "_"


class ColumnName(str):
    """A normalized snake_case column name that is still a str."""

    original: str

    def __new__(cls, raw: str) -> Self:
        normalized = _SEPARATORS.sub("_", raw.strip().lower()).strip("_")
        if not normalized:
            raise ValueError(f"invalid column name: {raw!r}")
        if normalized[0].isdigit():
            raise ValueError(f"column name cannot start with a digit: {raw!r}")
        instance = str.__new__(cls, normalized)  # the str value is fixed here
        # Keep the very first raw form, even when re-wrapping a ColumnName.
        instance.original = getattr(raw, "original", raw)
        return instance
