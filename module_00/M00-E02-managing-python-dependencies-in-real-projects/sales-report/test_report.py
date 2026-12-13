"""Test of the demo project (run with pytest from the project folder)."""

from report import revenue_by_region


def test_north_adds_its_two_sales() -> None:
    assert revenue_by_region("sales.csv")["north"] == 160.5
