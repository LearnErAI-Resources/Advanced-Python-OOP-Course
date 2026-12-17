"""+= mutates a mutable object with __iadd__; an immutable one is rebound."""


class Basket:
    """Mutable: += adds an item to this basket."""

    def __init__(self) -> None:
        self.items: list[str] = []

    def __iadd__(self, item: object) -> Basket:
        if not isinstance(item, str):
            return NotImplemented
        self.items.append(item)
        return self                          # in place: the same object


class Score:
    """Immutable value: only __add__, which builds a new Score."""

    def __init__(self, value: int) -> None:
        self.value = value

    def __add__(self, other: object) -> Score:
        if not isinstance(other, int):
            return NotImplemented
        return Score(self.value + other)


basket = Basket()
alias = basket
basket += "apple"
print(alias.items, alias is basket)          # -> ['apple'] True

score = Score(1)
old = score
score += 2                                   # no __iadd__: uses __add__, then rebinds
print(score.value, old.value, score is old)  # -> 3 1 False
