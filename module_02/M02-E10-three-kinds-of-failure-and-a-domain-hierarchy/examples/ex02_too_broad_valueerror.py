"""A broad except ValueError also catches failures it was never meant for."""


def amount_or_zero(line: str) -> float:
    """Anti-pattern: the try block covers more than the risky conversion."""
    try:
        _order_id, amount = line.split(",")     # ValueError if the format changes
        return float(amount)                    # ValueError for a bad amount
    except ValueError:
        return 0.0


def amount_or_zero_narrow(line: str) -> float:
    _order_id, amount = line.split(",")         # a format change still fails loudly
    try:
        return float(amount)                    # only the failure we expect
    except ValueError:
        return 0.0


print(amount_or_zero("7,abc"))                  # -> 0.0
print(amount_or_zero("7,12.5,EUR"))             # -> 0.0
try:
    amount_or_zero_narrow("7,12.5,EUR")
except ValueError as error:
    print(error)                                # -> too many values to unpack (expected 2, got 3)
