"""A sortable, loggable TokenUsage (STARTER - contains bugs).

After each LLM call, ``mini_agent`` records a ``TokenUsage``. The cost report
sorts usages from the most to the least expensive, deduplicates retries and
logs them.
"""

from decimal import Decimal
from functools import total_ordering


@total_ordering
class TokenUsage:
    """Tokens and cost of one LLM call."""

    def __init__(self, model: str, prompt_tokens: int, completion_tokens: int,
                 cost_usd: Decimal | str) -> None:
        self.model = model
        self.prompt_tokens = prompt_tokens
        self.completion_tokens = completion_tokens
        self.total_tokens = prompt_tokens + completion_tokens
        self.cost_usd = Decimal(cost_usd)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TokenUsage):
            return NotImplemented
        return vars(self) == vars(other)

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, TokenUsage):
            return NotImplemented
        return self.cost_usd < other.cost_usd


def most_expensive(usages: list[TokenUsage], n: int) -> list[TokenUsage]:
    """Return the ``n`` most expensive usages, most expensive first."""
    return sorted(usages)[:n]
