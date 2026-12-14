"""Non-mutating record normalization (STARTER - contains bugs).

``normalize_record`` cleans one raw customer record before validation.
``get_field`` reads a field with an optional default. Both must leave
their inputs untouched.
"""

from typing import Any


def normalize_record(
    record: dict[str, Any], defaults: dict[str, Any] | None = None
) -> dict[str, Any]:
    """Return a cleaned copy of ``record``."""
    result = record.copy()
    if isinstance(result.get("email"), str):
        result["email"] = result["email"].strip().lower()
    tags = result.get("tags")
    if isinstance(tags, list):
        for index, tag in enumerate(tags):
            tags[index] = tag.strip().lower()
    if defaults:
        for key, value in defaults.items():
            if not result.get(key):
                result[key] = value
    return result


def get_field(record: dict[str, Any], key: str, default: Any = None) -> Any:
    """Return ``record[key]``; if absent, return ``default`` or raise KeyError."""
    return record.get(key, default)
