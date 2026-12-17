"""Equal objects must have equal hashes; defining __eq__ removes the default hash."""


class EqOnly:
    def __init__(self, code: str) -> None:
        self.code = code

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, EqOnly):
            return NotImplemented
        return self.code == other.code


print(EqOnly.__hash__)                    # -> None
try:
    hash(EqOnly("ab-1"))
except TypeError as error:
    print(error)                          # -> unhashable type: 'EqOnly'


class Sku:
    def __init__(self, code: str) -> None:
        self.code = code.upper()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Sku):
            return NotImplemented
        return self.code == other.code

    def __hash__(self) -> int:
        return hash(self.code)            # exactly the fields used by __eq__


skus = {Sku("ab-1"), Sku("AB-1"), Sku("cd-2")}
print(len(skus))                          # -> 2
print(Sku("Ab-1") in skus)                # -> True
stock = {Sku("ab-1"): 10}
print(stock[Sku("AB-1")])                 # -> 10
