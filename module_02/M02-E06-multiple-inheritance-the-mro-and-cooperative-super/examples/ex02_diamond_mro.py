"""A diamond: two bases share one parent, which appears once, after both."""


class Step:
    pass


class Validate(Step):
    pass


class Deduplicate(Step):
    pass


class Clean(Validate, Deduplicate):
    pass


class StrictClean(Clean):
    pass


def mro(cls: type) -> str:
    return " > ".join(base.__name__ for base in cls.__mro__)


print(mro(Clean))          # -> Clean > Validate > Deduplicate > Step > object
print(mro(StrictClean))    # -> StrictClean > Clean > Validate > Deduplicate > Step > object
