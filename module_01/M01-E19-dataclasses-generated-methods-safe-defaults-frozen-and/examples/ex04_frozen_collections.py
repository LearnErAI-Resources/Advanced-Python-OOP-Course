"""frozen freezes the fields, not the objects they hold: convert collections."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Shallow:
    tags: list[str]


shallow = Shallow(["vip"])
shallow.tags.append("churn")              # allowed: the list itself is mutable
print(shallow)                            # -> Shallow(tags=['vip', 'churn'])
try:
    hash(shallow)
except TypeError as error:
    print(error)                          # -> unhashable type: 'list'


@dataclass(frozen=True, slots=True)
class Customer:
    email: str
    tags: tuple[str, ...] = ()
    segments: frozenset[str] = frozenset()

    def __post_init__(self) -> None:
        # Frozen: assign through object.__setattr__, once, during construction.
        object.__setattr__(self, "email", self.email.strip().lower())
        object.__setattr__(self, "tags", tuple(self.tags))
        object.__setattr__(self, "segments", frozenset(self.segments))


customer = Customer(" Ada@Example.com", ("vip",), frozenset({"b2b"}))
print(customer.tags, customer.email)      # -> ('vip',) ada@example.com
same = Customer("ada@example.com", ("vip",), frozenset({"b2b"}))
print(customer == same, hash(customer) == hash(same))   # -> True True
