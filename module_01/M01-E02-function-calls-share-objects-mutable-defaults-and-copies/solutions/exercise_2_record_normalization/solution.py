"""Non-mutating record normalization (REFERENCE SOLUTION)."""

import copy
from collections.abc import Mapping
from typing import Any

# [start:core]
_MISSING: Any = object()  # sentinel: "no default given", unlike None


def normalize_record(
    record: Mapping[str, Any], defaults: Mapping[str, Any] | None = None
) -> dict[str, Any]:
    """Return a cleaned copy of ``record``; neither argument is modified."""
    result = dict(record)  # new top-level dict; values still shared for now
    if isinstance(result.get("email"), str):
        result["email"] = result["email"].strip().lower()  # str: a new object
    if isinstance(result.get("tags"), list):
        cleaned = (tag.strip().lower() for tag in result["tags"])
        result["tags"] = list(dict.fromkeys(cleaned))  # new list, order kept
    for key, value in (defaults or {}).items():
        if key not in result:  # absent only: an explicit None is kept
            result[key] = copy.deepcopy(value)  # never share a default's list
    return result


def get_field(record: Mapping[str, Any], key: str, default: Any = _MISSING) -> Any:
    """Return ``record[key]``; if absent, return ``default`` or raise KeyError."""
    if key in record:
        return record[key]
    if default is _MISSING:
        raise KeyError(key)
    return default  # may legitimately be None
# [end:core]
