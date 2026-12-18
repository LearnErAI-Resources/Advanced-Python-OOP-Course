"""frozen=True: immutable and hashable; slots=True: no __dict__; order=True: sortable."""

from dataclasses import FrozenInstanceError, dataclass


@dataclass(frozen=True, slots=True, order=True)
class Version:
    major: int
    minor: int
    patch: int


version = Version(1, 10, 0)
try:
    version.major = 2
except FrozenInstanceError as error:
    print(error)                                # -> cannot assign to field 'major'

print(hash(version) == hash(Version(1, 10, 0)))  # -> True
# order=True compares the fields as a tuple: (1, 9, 3) < (1, 10, 0)
print(sorted([version, Version(1, 9, 3)]))  # -> [Version(major=1, minor=9, patch=3), Version(major=1, minor=10, patch=0)]
print(max(Version(0, 12, 1), version).minor)   # -> 10
print(hasattr(version, "__dict__"))            # -> False
