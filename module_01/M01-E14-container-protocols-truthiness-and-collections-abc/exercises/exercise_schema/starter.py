"""A read-only Schema as a Mapping (STARTER - contains bugs).

A ``Schema`` maps column names to type names. It is shared by every step of an
``ingest`` pipeline, so no step may modify it; steps build new schemas instead.
"""

ALLOWED_TYPES = ("int", "float", "str", "bool", "datetime")


class Schema(dict[str, str]):
    """Column name -> type name. Must be read-only."""

    def select(self, *names: str) -> dict[str, str]:
        """A new schema with only ``names``, in that order."""
        return {name: self[name] for name in names}
