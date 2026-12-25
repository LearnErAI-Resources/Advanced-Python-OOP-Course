"""A module global and an object built inside a method, then both made explicit."""

SETTINGS = {"currency": "EUR"}                 # module-level, mutable, shared


class PriceFormatter:
    def __init__(self, *, currency: str) -> None:
        self._currency = currency

    def format(self, amount: float) -> str:
        return f"{amount:.2f} {self._currency}"


class HiddenInvoiceLine:
    def __init__(self, amount: float) -> None:
        self.amount = amount

    def render(self) -> str:                   # builds its collaborator from a global
        return PriceFormatter(currency=SETTINGS["currency"]).format(self.amount)


class InvoiceLine:
    def __init__(self, amount: float, *, formatter: PriceFormatter) -> None:
        self.amount = amount
        self._formatter = formatter            # received, visible in the signature

    def render(self) -> str:
        return self._formatter.format(self.amount)


hidden = HiddenInvoiceLine(12.5)
explicit = InvoiceLine(12.5, formatter=PriceFormatter(currency="EUR"))
SETTINGS["currency"] = "USD"                   # another module changes the global
print(hidden.render())                         # -> 12.50 USD
print(explicit.render())                       # -> 12.50 EUR
