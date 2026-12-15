"""A normalized ColumnName(str) (STARTER - does not normalize).

Column names arrive from spreadsheets as " Order Date ", "Customer-ID" or
"unit__price ($)". ``ColumnName`` must turn them into snake_case names while
remaining a real ``str``, usable anywhere a string is expected.
"""


class ColumnName(str):
    """A normalized snake_case column name that is still a str."""

    def __init__(self, raw: str) -> None:
        self.original = raw
        normalized = raw.strip().lower().replace(" ", "_")
        self = normalized
