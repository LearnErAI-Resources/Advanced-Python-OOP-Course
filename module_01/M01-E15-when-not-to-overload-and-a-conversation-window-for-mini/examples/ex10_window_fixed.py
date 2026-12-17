"""Composition + collections.abc.Sequence: every operation keeps the window type."""

from collections.abc import Iterable, Mapping, Sequence
from typing import Self, overload

Message = dict[str, str]


class MessageWindow(Sequence[Message]):
    """The messages sent to the LLM, with a token budget."""

    def __init__(self, messages: Iterable[Mapping[str, str]], *, token_budget: int) -> None:
        self._messages = [dict(m) for m in messages]   # our own list
        self.token_budget = token_budget

    def __repr__(self) -> str:
        return f"MessageWindow({len(self)} messages, token_budget={self.token_budget})"

    def __len__(self) -> int:
        return len(self._messages)

    @overload
    def __getitem__(self, index: int) -> Message: ...
    @overload
    def __getitem__(self, index: slice) -> Self: ...
    def __getitem__(self, index: int | slice) -> Message | Self:
        if isinstance(index, slice):
            return type(self)(self._messages[index], token_budget=self.token_budget)
        return dict(self._messages[index])             # a copy: the window stays intact

    def __add__(self, other: object) -> Self:
        if not isinstance(other, MessageWindow):
            return NotImplemented
        if other.token_budget != self.token_budget:
            raise ValueError("cannot join windows with different token budgets")
        return type(self)([*self, *other], token_budget=self.token_budget)


window = MessageWindow([{"role": "user", "content": "Hi"},
                        {"role": "assistant", "content": "Hello!"},
                        {"role": "user", "content": "Summarize the report."}],
                       token_budget=2000)

print(window[-2:])                  # -> MessageWindow(2 messages, token_budget=2000)
print(window + window[:1])          # -> MessageWindow(4 messages, token_budget=2000)
print(window[0]["content"], window.index(window[1]))   # -> Hi 1
print([m["role"] for m in reversed(window)])  # -> ['user', 'assistant', 'user']
