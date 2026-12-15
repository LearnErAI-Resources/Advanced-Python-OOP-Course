"""A validated DatasetSchema constructor (STARTER - contains bugs).

A ``DatasetSchema`` describes the columns of a dataset in ``ingest``: a name
and a mapping {column name: type name}. Invalid schemas currently get through
and fail much later, deep inside the pipeline.
"""

ALLOWED_TYPES = ("int", "float", "str", "bool", "datetime")


class DatasetSchema:
    """Name and column types of a dataset; always valid once constructed."""

    def __init__(self, name: str, columns: dict[str, str]) -> None:
        self.name = name
        self.columns = columns
        if len(set(columns)) != len(columns):
            raise ValueError("duplicate column")
        for type_name in columns.values():
            if type_name not in ALLOWED_TYPES:
                raise ValueError(f"unknown type {type_name!r}")

    def column_names(self) -> list[str]:
        """Return the column names, in definition order."""
        return list(self.columns)
