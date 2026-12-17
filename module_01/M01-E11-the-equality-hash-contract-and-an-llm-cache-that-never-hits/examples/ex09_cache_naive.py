"""An LLM response cache that never hits (anti-pattern)."""

from collections.abc import Callable


class CacheKey:
    def __init__(self, model: str, prompt: str, temperature: float) -> None:
        self.model, self.prompt, self.temperature = model, prompt, temperature


cache: dict[CacheKey, str] = {}


def cached_complete(model: str, prompt: str, temperature: float,
                    llm: Callable[[str], str]) -> str:
    key = CacheKey(model, prompt, temperature)
    if key not in cache:              # identity equality: always a new key
        cache[key] = llm(prompt)
    return cache[key]


calls: list[str] = []


def fake_llm(prompt: str) -> str:
    calls.append(prompt)              # count the paid API calls
    return f"summary of {len(prompt)} characters"


cached_complete("gpt-4o", "Summarize the Q3 report.", 0.0, fake_llm)
cached_complete("gpt-4o", "Summarize the Q3 report.", 0.0, fake_llm)
print(len(calls), len(cache))         # -> 2 2
