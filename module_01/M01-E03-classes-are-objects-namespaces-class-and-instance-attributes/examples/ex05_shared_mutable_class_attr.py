"""A mutable class attribute is shared by every instance."""


class ValidationReport:
    errors: list[str] = []               # anti-pattern: ONE list for the class

    def add_error(self, message: str) -> None:
        self.errors.append(message)      # finds the class list, mutates it


orders = ValidationReport()
customers = ValidationReport()
orders.add_error("order 17: negative amount")
print(customers.errors)                  # -> ['order 17: negative amount']
print(orders.errors is ValidationReport.errors)  # -> True


class FixedValidationReport:
    def __init__(self) -> None:
        self.errors: list[str] = []      # one new list per instance

    def add_error(self, message: str) -> None:
        self.errors.append(message)


orders_fixed = FixedValidationReport()
customers_fixed = FixedValidationReport()
orders_fixed.add_error("order 17: negative amount")
print(customers_fixed.errors)            # -> []
