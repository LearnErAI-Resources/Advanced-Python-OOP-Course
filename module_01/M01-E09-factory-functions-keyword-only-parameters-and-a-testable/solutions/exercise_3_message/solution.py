"""Message.user() / .system() constructors (REFERENCE SOLUTION)."""

from typing import Self


class Message:
    """One chat message: a role, a content and, for tool results, a name."""

    ROLES = ("system", "user", "assistant", "tool")

    def __init__(self, role: str, content: str, *, name: str | None = None) -> None:
        if role not in self.ROLES:
            raise ValueError(f"role must be one of {self.ROLES}, got {role!r}")
        if not content.strip():
            raise ValueError("content is empty")
        if role == "tool" and not name:
            raise ValueError("a tool message needs the tool name")
        self.role, self.content, self.name = role, content, name

    @classmethod
    def system(cls, content: str) -> Self:
        return cls("system", content)

    @classmethod
    def user(cls, content: str, *, name: str | None = None) -> Self:
        return cls("user", content, name=name)

    @classmethod
    def assistant(cls, content: str) -> Self:
        return cls("assistant", content)

    @classmethod
    def tool(cls, content: str, *, name: str) -> Self:
        return cls("tool", content, name=name)  # name is required here

    def to_dict(self) -> dict[str, str]:
        """The JSON payload expected by chat APIs; a new dict at every call."""
        payload = {"role": self.role, "content": self.content}
        if self.name is not None:
            payload["name"] = self.name
        return payload
