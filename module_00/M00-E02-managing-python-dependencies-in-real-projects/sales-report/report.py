"""Print the revenue per region of a small sales file."""

import pandas as pd


def revenue_by_region(path: str) -> dict[str, float]:
    """Total amount per region, read from a CSV file with region and amount columns."""
    sales = pd.read_csv(path)
    return sales.groupby("region")["amount"].sum().to_dict()


if __name__ == "__main__":
    print(revenue_by_region("sales.csv"))
