"""A TokenBudget that can never go negative (STARTER).

A mini_agent run gets a token budget: every LLM call spends the tokens it
used, and the agent must stop before the budget is exceeded. Today the
budget's counters are public, spend() subtracts without checking, and nothing
stops remaining from going below zero.

Your task: make TokenBudget enforce its own rule (tell, don't ask):

- TokenBudget(limit): limit is an int > 0; a bool is rejected.
- limit, used and remaining are read-only properties; remaining is computed
  and is never negative.
- spend(tokens) spends tokens (an int >= 0, not a bool). If tokens exceeds
  what remains, it raises ValueError and the budget is unchanged.
- can_afford(tokens) returns True when spend(tokens) would succeed; it
  validates tokens like spend().
- spend_usage(usage) spends usage.total_tokens.
- A count of the wrong type (bool, float, str) raises TypeError; a count of
  the right type that breaks a rule (negative, zero limit, overspend) raises
  ValueError.

TokenUsage is given, reduced to what this exercise needs.
"""


class TokenUsage:
    """Tokens of one LLM call (reduced)."""

    def __init__(self, model: str, prompt_tokens: int, completion_tokens: int) -> None:
        if prompt_tokens < 0 or completion_tokens < 0:
            raise ValueError("token counts cannot be negative")
        self.model = model
        self.prompt_tokens = prompt_tokens
        self.completion_tokens = completion_tokens
        self.total_tokens = prompt_tokens + completion_tokens


class TokenBudget:
    """Tokens a run may still spend."""

    def __init__(self, limit: int) -> None:
        self.limit = limit
        self.used = 0
        self.remaining = limit

    def spend(self, tokens: int) -> None:
        self.used += tokens
        self.remaining -= tokens

    def can_afford(self, tokens: int) -> bool:
        return tokens <= self.remaining

    def spend_usage(self, usage: TokenUsage) -> None:
        self.spend(usage.total_tokens)
