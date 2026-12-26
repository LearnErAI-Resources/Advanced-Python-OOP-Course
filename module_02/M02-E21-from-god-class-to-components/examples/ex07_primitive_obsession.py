"""Money as float and a reject as a tuple (anti-pattern), then domain types."""

from decimal import ROUND_HALF_UP, Decimal

print(round(2.675, 2))                     # -> 2.67
print(f"{2.675:.20f}")                     # -> 2.67499999999999982236
reject = (4, "invalid amount")             # which field is which? any code can build one
print(reject[1])                           # -> invalid amount

CENT = Decimal("0.01")
print(Decimal("2.675").quantize(CENT, ROUND_HALF_UP))   # -> 2.68


class RecordError(Exception):              # a reject is a domain error
    def __init__(self, line: int, reason: str) -> None:
        super().__init__(f"line {line}: {reason}")
        self.line = line
        self.reason = reason


error = RecordError(4, "invalid amount")
print(error, error.line)                   # -> line 4: invalid amount 4
