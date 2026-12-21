"""A property that returns internal state lets callers bypass every rule."""

from types import MappingProxyType

ALLOWED_TYPES = frozenset({"int", "str", "float"})


class Schema:
    def __init__(self, columns: dict[str, str]) -> None:
        if not set(columns.values()) <= ALLOWED_TYPES:
            raise ValueError("unknown column type")
        self._columns = dict(columns)            # defensive copy of the input

    @property
    def leaky_columns(self) -> dict[str, str]:
        return self._columns                     # the internal dict itself

    @property
    def columns(self) -> MappingProxyType[str, str]:
        return MappingProxyType(self._columns)   # read-only view


schema = Schema({"id": "int", "email": "str"})
schema.leaky_columns["id"] = "uuid"              # no check runs
print(schema.columns["id"])                      # -> uuid
try:
    schema.columns["id"] = "int"
except TypeError as error:
    print(error)       # -> 'mappingproxy' object does not support item assignment
