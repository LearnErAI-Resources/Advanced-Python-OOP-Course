"""A sentinel tells "missing" apart from "explicitly None"."""

_MISSING = object()   # a unique object: nothing else is identical to it


def describe(record: dict[str, object], key: str) -> str:
    value = record.get(key, _MISSING)
    if value is _MISSING:
        return f"{key}: absent"
    if value is None:
        return f"{key}: present but null"
    return f"{key}: {value!r}"


row = {"email": None, "country": "FR"}
print(describe(row, "email"))     # -> email: present but null
print(describe(row, "phone"))     # -> phone: absent
print(describe(row, "country"))   # -> country: 'FR'
