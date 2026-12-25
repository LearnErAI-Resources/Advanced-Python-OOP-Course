"""A class with three reasons to change (anti-pattern)."""


class DailySalesReport:
    def __init__(self, csv_text: str) -> None:
        self.csv_text = csv_text

    def build(self) -> str:
        lines = self.csv_text.strip().splitlines()[1:]
        amounts = [float(line.split(",")[1]) for line in lines]   # 1: the input format
        total = sum(amount for amount in amounts if amount > 0)   # 2: the business rule
        return f"<p>Total sales: {total:.2f}</p>"                 # 3: the output format


report = DailySalesReport("id,amount\n1,12.5\n2,-3\n3,7.5")
print(report.build())                         # -> <p>Total sales: 20.00</p>
