"""An interned ModelId (REFERENCE SOLUTION)."""

from typing import ClassVar


class ModelId:
    """Interned model identifier: one object per normalized "provider/name"."""

    _registry: ClassVar[dict[str, ModelId]] = {}  # the cache is shared on purpose
    provider: str
    name: str
    key: str
    calls: int

    def __new__(cls, raw: str) -> ModelId:
        provider, separator, name = raw.strip().lower().partition("/")
        provider, name = provider.strip(), name.strip()
        if not separator or not provider or not name or "/" in name:
            raise ValueError(f"model id must look like 'provider/name': {raw!r}")
        key = f"{provider}/{name}"
        if key not in cls._registry:  # create and initialize once
            instance = object.__new__(cls)
            instance.provider, instance.name, instance.key = provider, name, key
            instance.calls = 0
            cls._registry[key] = instance
        return cls._registry[key]  # no __init__: nothing is reset

    def record_call(self) -> None:
        """Count one call to this model."""
        self.calls += 1


def known_model_ids() -> list[str]:
    """Return the keys of every ModelId created so far, sorted."""
    return sorted(ModelId._registry)  # a new list: callers cannot edit the cache
