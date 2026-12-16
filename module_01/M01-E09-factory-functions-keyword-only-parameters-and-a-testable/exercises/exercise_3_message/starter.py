"""Message.user() / .system() constructors (STARTER - contains bugs).

``mini_agent`` sends a list of messages to the LLM. Building them by hand,
``Message("usr", "hi")``, produced invalid roles in production. Named
constructors must make the common cases short and the mistakes impossible.
"""


class Message:
    """One chat message: a role, a content and, for tool results, a name."""

    ROLES = ("system", "user", "assistant", "tool")

    def __init__(self, role: str, content: str, name: str | None = None) -> None:
        self.role = role
        self.content = content
        self.name = name

    @classmethod
    def system(cls, content: str) -> Message:
        return Message("system", content)

    @classmethod
    def user(cls, content: str, name: str | None = None) -> Message:
        return Message("user", content, name)

    @classmethod
    def assistant(cls, content: str) -> Message:
        return Message("assistant", content)

    @classmethod
    def tool(cls, content: str, name: str | None = None) -> Message:
        return Message("tool", content, name)

    def to_dict(self) -> dict[str, str]:
        """The JSON payload expected by chat APIs."""
        return vars(self)
