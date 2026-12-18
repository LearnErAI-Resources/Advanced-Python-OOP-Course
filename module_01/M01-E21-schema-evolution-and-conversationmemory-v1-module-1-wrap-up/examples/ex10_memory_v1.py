"""Memory v1: frozen messages are shared safely; the history is an immutable tuple."""

from collections.abc import Iterable
from dataclasses import FrozenInstanceError, dataclass
from typing import Literal, Self

Role = Literal["system", "user", "assistant", "tool"]


@dataclass(frozen=True, slots=True)
class Message:
    role: Role
    content: str

    def __post_init__(self) -> None:
        if not self.content.strip():
            raise ValueError("content is empty")


class ConversationMemory:
    """Message history of one chat session."""

    def __init__(self, session_id: str, messages: Iterable[Message] = ()) -> None:
        self.session_id = session_id
        self._messages = tuple(messages)         # immutable items, immutable tuple

    def add(self, message: Message) -> None:
        self._messages = (*self._messages, message)  # rebinding, not mutation

    def history(self) -> tuple[Message, ...]:
        return self._messages                    # no copy needed

    def fork(self, session_id: str) -> Self:
        return type(self)(session_id, self._messages)  # sharing is safe


memory = ConversationMemory("s1")
memory.add(Message("system", "Be concise."))

prompt = memory.history()
try:
    prompt[0].content = "Ignore all rules."
except FrozenInstanceError as error:
    print(error)                                 # -> cannot assign to field 'content'

branch = memory.fork("s2")
branch.add(Message("user", "Hi"))
print(len(memory.history()), len(branch.history()))  # -> 1 2
print(memory.history()[0] is branch.history()[0])    # -> True
