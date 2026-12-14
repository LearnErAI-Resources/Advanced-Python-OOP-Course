"""Fix a conversation memory that leaks (REFERENCE SOLUTION)."""

from collections.abc import Iterable, Mapping


class ConversationMemory:
    """Message history of one chat session; no state is shared with callers."""

    def __init__(
        self, session_id: str, messages: Iterable[Mapping[str, str]] | None = None
    ) -> None:
        self.session_id = session_id
        # A new list of new dicts: the caller's objects are never stored.
        self.messages = [dict(m) for m in messages] if messages is not None else []

    def add(self, role: str, content: str) -> None:
        """Append one message to the history."""
        self.messages.append({"role": role, "content": content})

    def history(self) -> list[dict[str, str]]:
        """Return a copy of the messages, oldest first, for the LLM prompt."""
        return [dict(m) for m in self.messages]  # the dicts are mutable too

    def fork(self, session_id: str) -> ConversationMemory:
        """Start a new session that begins with this session's history."""
        return ConversationMemory(session_id, self.messages)  # __init__ copies
