"""A validated DatasetSchema constructor (REFERENCE SOLUTION)."""

from collections.abc import Mapping

ALLOWED_TYPES = ("int", "float", "str", "bool", "datetime")


class DatasetSchema:
    """Name and column types of a dataset; always valid once constructed."""

    def __init__(self, name: str, columns: Mapping[str, str]) -> None:
        problems: list[str] = []
        clean_name = name.strip()
        if not clean_name:
            problems.append("dataset name is empty")
        if not columns:
            problems.append("schema has no column")

        clean_columns: dict[str, str] = {}
        seen: set[str] = set()
        for raw_column, type_name in columns.items():
            column = raw_column.strip()
            if not column:
                problems.append("a column name is empty")
                continue
            if column.lower() in seen:
                problems.append(f"duplicate column {column!r}")
            seen.add(column.lower())
            if type_name not in ALLOWED_TYPES:
                problems.append(f"column {column!r}: unknown type {type_name!r}")
            clean_columns[column] = type_name

        if problems:  # report every problem at once, store nothing
            raise ValueError("invalid schema: " + "; ".join(problems))
        self.name = clean_name
        self.columns = clean_columns  # our own dict, not the caller's

    def column_names(self) -> list[str]:
        """Return the column names, in definition order."""
        return list(self.columns)
