"""An interned ModelId (STARTER - contains bugs).

``mini_agent`` refers to LLMs by ids such as "openai/gpt-4o". The cost tracker
counts calls per model on the ``ModelId`` object, so every spelling of one id
must give the same object, and that object must never be reset.
"""

from typing import ClassVar


class ModelId:
    """Interned model identifier: one object per "provider/name"."""

    _registry: ClassVar[dict[str, ModelId]] = {}

    def __new__(cls, raw: str) -> ModelId:
        if "/" not in raw:
            raise ValueError(f"model id must look like 'provider/name': {raw!r}")
        if raw not in cls._registry:
            cls._registry[raw] = object.__new__(cls)
        return cls._registry[raw]

    def __init__(self, raw: str) -> None:
        self.provider, _, self.name = raw.partition("/")
        self.key = raw
        self.calls = 0

    def record_call(self) -> None:
        """Count one call to this model."""
        self.calls += 1


def known_model_ids() -> list[str]:
    """Return the keys of every ModelId created so far, sorted."""
    return list(ModelId._registry)
