"""INGEST_MIN_AMOUNT=nan: the legacy silently writes nothing; v2 refuses the setting."""

from decimal import Decimal, InvalidOperation

total, minimum = 12.50, float("nan")
print(total >= minimum)                    # -> False
try:
    keep = Decimal("12.50") >= Decimal("NaN")
except InvalidOperation:
    print("InvalidOperation")              # -> InvalidOperation


def parse_minimum(text: str) -> Decimal:   # ingest v2's converter
    value = Decimal(text)
    if value.is_nan():
        raise ValueError(f"not a number: {text!r}")
    return value                           # negative or infinite: allowed, as before


print(parse_minimum("-1"), parse_minimum("inf"))  # -> -1 Infinity
try:
    parse_minimum("nan")
except ValueError as error:
    print(error)                           # -> not a number: 'nan'
