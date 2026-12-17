"""A value-object cache key: normalized, comparable, hashable, readable in logs."""

from collections.abc import Callable


class CacheKey:
    """Key of the LLM response cache. Do not modify its attributes."""

    def __init__(self, model: str, prompt: str, temperature: float) -> None:
        self.model = model.strip().lower()
        self.prompt = " ".join(prompt.split())     # collapse whitespace
        self.temperature = round(float(temperature), 2)

    def _fields(self) -> tuple[str, str, float]:
        return (self.model, self.prompt, self.temperature)

    def __repr__(self) -> str:
        return (f"CacheKey(model={self.model!r}, prompt={self.prompt!r}, "
                f"temperature={self.temperature!r})")

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CacheKey):
            return NotImplemented
        return self._fields() == other._fields()

    def __hash__(self) -> int:
        return hash(self._fields())                # same fields as __eq__


cache: dict[CacheKey, str] = {}
calls: list[str] = []


def cached_complete(model: str, prompt: str, temperature: float,
                    llm: Callable[[str], str]) -> str:
    key = CacheKey(model, prompt, temperature)
    if key not in cache:
        cache[key] = llm(key.prompt)
    return cache[key]


def fake_llm(prompt: str) -> str:
    calls.append(prompt)
    return f"summary of {len(prompt)} characters"


cached_complete("gpt-4o", "Summarize the Q3 report.", 0, fake_llm)
cached_complete("GPT-4o ", "Summarize  the Q3\nreport.", 0.0, fake_llm)
print(len(calls), len(cache))    # -> 1 1
print(next(iter(cache)))  # -> CacheKey(model='gpt-4o', prompt='Summarize the Q3 report.', temperature=0.0)
