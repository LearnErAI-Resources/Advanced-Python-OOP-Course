"""Never test the result of __eq__ for truth: NotImplemented is not a boolean."""


class Sku:
    def __init__(self, code: str) -> None:
        self.code = code.upper()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Sku):
            return NotImplemented
        return self.code == other.code

    def __ne__(self, other: object) -> bool:  # anti-pattern: not needed at all
        return not self.__eq__(other)


print(Sku("a") != Sku("b"))                   # -> True
try:
    print(Sku("a") != "a")                    # __eq__ returned NotImplemented
except TypeError as error:
    print(error)       # -> NotImplemented should not be used in a boolean context
