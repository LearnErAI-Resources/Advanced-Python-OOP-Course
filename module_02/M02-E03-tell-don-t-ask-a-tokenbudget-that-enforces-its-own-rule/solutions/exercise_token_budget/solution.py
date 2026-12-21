"""A TokenBudget that can never go negative (REFERENCE SOLUTION)."""


class TokenUsage:
    """Tokens of one LLM call (reduced)."""

    def __init__(self, model: str, prompt_tokens: int, completion_tokens: int) -> None:
        if prompt_tokens < 0 or completion_tokens < 0:
            raise ValueError("token counts cannot be negative")
        self.model = model
        self.prompt_tokens = prompt_tokens
        self.completion_tokens = completion_tokens
        self.total_tokens = prompt_tokens + completion_tokens


# [start:core]
def _count(name: str, value: int) -> int:
    """Return value if it is a non-negative int (not a bool), else raise."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an int, got {value!r}")
    if value < 0:
        raise ValueError(f"{name} must be >= 0, got {value}")
    return value


class TokenBudget:
    """Tokens a run may still spend. Invariant: 0 <= used <= limit."""

    def __init__(self, limit: int) -> None:
        if _count("limit", limit) == 0:
            raise ValueError("limit must be > 0")
        self._limit = limit
        self._used = 0                   # the only state that changes

    def __repr__(self) -> str:
        return f"TokenBudget(limit={self._limit}, used={self._used})"

    @property
    def limit(self) -> int:
        return self._limit

    @property
    def used(self) -> int:
        return self._used

    @property
    def remaining(self) -> int:
        return self._limit - self._used  # computed: cannot drift from used

    def can_afford(self, tokens: int) -> bool:
        return _count("tokens", tokens) <= self.remaining

    def spend(self, tokens: int) -> None:
        """Spend tokens, or raise ValueError and change nothing."""
        if not self.can_afford(tokens):
            raise ValueError(f"cannot spend {tokens} tokens, "
                             f"{self.remaining} remaining")
        self._used += tokens             # reached only when the rule holds

    def spend_usage(self, usage: TokenUsage) -> None:
        self.spend(usage.total_tokens)
# [end:core]
