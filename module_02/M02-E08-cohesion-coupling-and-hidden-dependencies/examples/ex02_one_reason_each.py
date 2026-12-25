"""The same report, one reason to change per piece."""


def parse_amounts(csv_text: str) -> list[float]:
    """Changes when the input format changes."""
    lines = csv_text.strip().splitlines()[1:]
    return [float(line.split(",")[1]) for line in lines]


def total_sales(amounts: list[float]) -> float:
    """Changes when the business rule changes: refunds are not sales."""
    return sum(amount for amount in amounts if amount > 0)


def render_html(total: float) -> str:
    """Changes when the output format changes."""
    return f"<p>Total sales: {total:.2f}</p>"


amounts = parse_amounts("id,amount\n1,12.5\n2,-3\n3,7.5")
print(total_sales(amounts))                   # -> 20.0
print(render_html(total_sales(amounts)))      # -> <p>Total sales: 20.00</p>
