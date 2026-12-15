"""Session isolation checks for an agent memory (STARTER - incomplete).

``find_isolation_bugs`` probes a conversation-memory class with the API of
the M01-E02 exercise: ``cls(session_id, messages=None)``, ``add(role, content)`` and
``history()``. It returns the codes of the isolation checks that fail, in
the order of ``CHECKS``. The first check is written for you.
"""

from typing import Any

CHECKS = ("shared-history", "mutable-class-attribute", "leaky-history", "seed-aliasing")


def find_isolation_bugs(memory_cls: type[Any]) -> list[str]:
    """Return the codes of the failed checks, in the order of CHECKS."""
    bugs: list[str] = []

    first, second = memory_cls("s1"), memory_cls("s2")
    first.add("user", "only in s1")
    if second.history():
        bugs.append("shared-history")

    # TODO: "mutable-class-attribute", "leaky-history", "seed-aliasing"
    return bugs
