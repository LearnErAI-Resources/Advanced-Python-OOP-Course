"""__eq__ returns NotImplemented for types it does not know."""


class Sku:
    """A product code, compared without regard to case."""

    def __init__(self, code: str) -> None:
        self.code = code.upper()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Sku):
            return NotImplemented             # let Python ask the other operand
        return self.code == other.code


print(Sku("ab-1") == Sku("AB-1"))             # -> True
print(Sku("ab-1") != Sku("ab-2"))             # -> True
print(Sku("ab-1") == "AB-1")                  # -> False


class LegacyCode:
    """An older code type that knows how to compare itself with a Sku."""

    def __init__(self, raw: str) -> None:
        self.raw = raw

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Sku):
            return other.code == self.raw.upper()
        return NotImplemented


print(Sku("ab-1") == LegacyCode("ab-1"))      # -> True


class BadSku(Sku):
    def __eq__(self, other: object) -> bool:  # anti-pattern
        return isinstance(other, Sku) and self.code == other.code


print(BadSku("ab-1") == LegacyCode("ab-1"))   # -> False
print(LegacyCode("ab-1") == BadSku("ab-1"))   # -> True
