"""Mini-challenge - Count the instances of each subclass separately."""


class Tracked:
    """Base class: every class counts its own direct instances."""

    instances = 0

    def __init__(self) -> None:
        cls = type(self)
        # Read the counter from this class's own namespace only: a plain
        # ``cls.instances`` would fall back to the parent's value.
        cls.instances = vars(cls).get("instances", 0) + 1
