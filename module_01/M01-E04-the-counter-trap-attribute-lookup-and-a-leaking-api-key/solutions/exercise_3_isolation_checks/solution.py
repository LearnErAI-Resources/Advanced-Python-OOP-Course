"""Session isolation checks for an agent memory (REFERENCE SOLUTION)."""

import copy
from typing import Any

CHECKS = ("shared-history", "mutable-class-attribute", "leaky-history", "seed-aliasing")


def find_isolation_bugs(memory_cls: type[Any]) -> list[str]:
    """Return the codes of the failed checks, in the order of CHECKS."""
    bugs: list[str] = []

    # Two new sessions must start empty and stay independent.
    first, second = memory_cls("s1"), memory_cls("s2")
    first.add("user", "only in s1")
    if second.history():
        bugs.append("shared-history")

    # A list, dict or set stored on the class is shared by every instance.
    # Dunder names are Python's own bookkeeping (__annotations_cache__, ...).
    shared = [name for name, value in vars(memory_cls).items()
              if isinstance(value, (list, dict, set))
              and not (name.startswith("__") and name.endswith("__"))]
    if shared:
        bugs.append("mutable-class-attribute")

    # Editing what history() returns must not change the memory.
    memory = memory_cls("s3")
    memory.add("user", "Hi")
    before = copy.deepcopy(memory.history())
    returned = memory.history()
    returned[-1]["content"] = "edited"
    returned.append({"role": "user", "content": "injected"})
    if memory.history() != before:
        bugs.append("leaky-history")

    # The caller's seed list must not be stored or modified.
    seed = [{"role": "system", "content": "Be concise."}]
    seeded = memory_cls("s4", seed)
    seeded.add("user", "Hi")
    if len(seed) != 1:
        bugs.append("seed-aliasing")

    return bugs
