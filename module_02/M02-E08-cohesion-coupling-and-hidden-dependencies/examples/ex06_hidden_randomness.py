"""The module-level random generator is shared, hidden state."""

import random

ROW_IDS = list(range(1, 11))


def audit_sample(row_ids: list[int], k: int) -> list[int]:
    """Hidden dependency: any code may reseed or consume the global generator."""
    return random.sample(row_ids, k)


def audit_sample_with(row_ids: list[int], k: int, *, rng: random.Random) -> list[int]:
    """The generator is a parameter: a seeded one makes the sample reproducible."""
    return rng.sample(row_ids, k)


first = audit_sample_with(ROW_IDS, 3, rng=random.Random(7))
again = audit_sample_with(ROW_IDS, 3, rng=random.Random(7))
print(first == again)          # -> True
print(first)                   # -> [6, 3, 7]
