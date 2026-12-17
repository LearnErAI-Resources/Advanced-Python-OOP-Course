"""A conversation window that subclasses list (anti-pattern)."""


class MessageWindow(list[dict[str, str]]):
    """The messages sent to the LLM, with a token budget."""

    def __init__(self, messages: list[dict[str, str]], token_budget: int) -> None:
        list.__init__(self, messages)
        self.token_budget = token_budget


window = MessageWindow([{"role": "user", "content": "Hi"},
                        {"role": "assistant", "content": "Hello!"},
                        {"role": "user", "content": "Summarize the report."}],
                       token_budget=2000)

recent = window[-2:]                       # list.__getitem__ builds a plain list
print(type(recent).__name__)               # -> list
print(hasattr(recent, "token_budget"))     # -> False
print(type(window + window).__name__)      # -> list
print("token_budget" in repr(window))      # -> False
