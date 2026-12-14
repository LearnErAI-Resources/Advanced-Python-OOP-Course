"""Fix a conversation memory that leaks (STARTER - contains bugs).

``ConversationMemory`` keeps the message history of one chat session of
``mini_agent``. In production, a user saw another user's messages.
"""


class ConversationMemory:
    """Message history of one chat session."""

    def __init__(self, session_id: str, messages: list[dict[str, str]] = []) -> None:
        self.session_id = session_id
        self.messages = messages

    def add(self, role: str, content: str) -> None:
        """Append one message to the history."""
        self.messages.append({"role": role, "content": content})

    def history(self) -> list[dict[str, str]]:
        """Return the messages, oldest first, for the LLM prompt."""
        return self.messages

    def fork(self, session_id: str) -> ConversationMemory:
        """Start a new session that begins with this session's history."""
        return ConversationMemory(session_id, self.messages)
