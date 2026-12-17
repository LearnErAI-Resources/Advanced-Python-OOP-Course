"""A sortable, loggable TokenUsage (REFERENCE SOLUTION)."""

from collections.abc import Iterable
from decimal import Decimal
from functools import total_ordering


@total_ordering
class TokenUsage:
    """Tokens and cost of one LLM call. Do not modify its attributes."""

    def __init__(self, model: str, prompt_tokens: int, completion_tokens: int,
                 cost_usd: Decimal | str) -> None:
        if prompt_tokens < 0 or completion_tokens < 0:
            raise ValueError("token counts cannot be negative")
        self.model = model
        self.prompt_tokens = prompt_tokens
        self.completion_tokens = completion_tokens
        self.total_tokens = prompt_tokens + completion_tokens
        self.cost_usd = Decimal(cost_usd)

    # [start:core]
    def _sort_key(self) -> tuple[Decimal, int, str, int]:
        """Cost, then tokens, then model: every field of __eq__ takes part."""
        return (self.cost_usd, self.total_tokens, self.model, self.prompt_tokens)

    def __repr__(self) -> str:
        return (f"TokenUsage(model={self.model!r}, prompt_tokens={self.prompt_tokens}, "
                f"completion_tokens={self.completion_tokens}, "
                f"cost_usd={self.cost_usd!r})")

    def __str__(self) -> str:
        return f"{self.model}: {self.total_tokens:,} tokens, ${self.cost_usd}"

    def __format__(self, spec: str) -> str:
        if spec == "":
            return str(self)
        if spec == "short":
            return f"{self.total_tokens / 1000:.1f}k tok ${self.cost_usd:.2f}"
        raise ValueError(f"unknown format {spec!r} for TokenUsage")

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TokenUsage):
            return NotImplemented
        return self._sort_key() == other._sort_key()

    def __hash__(self) -> int:
        return hash(self._sort_key())

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, TokenUsage):
            return NotImplemented
        return self._sort_key() < other._sort_key()
    # [end:core]


def most_expensive(usages: Iterable[TokenUsage], n: int) -> list[TokenUsage]:
    """Return the ``n`` most expensive usages, most expensive first."""
    return sorted(usages, reverse=True)[:n]
