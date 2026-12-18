"""Frozen Message and ToolCall models (REFERENCE SOLUTION)."""

import json
from collections.abc import Mapping
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Literal, Self

Role = Literal["system", "user", "assistant", "tool"]
ROLES: tuple[Role, ...] = ("system", "user", "assistant", "tool")  # module constant


@dataclass(frozen=True, slots=True)
class Message:
    """One chat message (its earlier API, now an immutable value)."""

    role: Role
    content: str
    name: str | None = field(default=None, kw_only=True)

    def __post_init__(self) -> None:
        if self.role not in ROLES:
            raise ValueError(f"role must be one of {ROLES}, got {self.role!r}")
        if not self.content.strip():
            raise ValueError("content is empty")
        if self.role == "tool" and not self.name:
            raise ValueError("a tool message needs the tool name")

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
        return cls("tool", content, name=name)

    def to_dict(self) -> dict[str, str]:
        payload = {"role": self.role, "content": self.content}
        if self.name is not None:
            payload["name"] = self.name
        return payload


# [start:core]
def freeze(value: Any) -> Any:
    """A deep read-only copy: mappings -> MappingProxyType, lists -> tuples."""
    if isinstance(value, Mapping):
        return MappingProxyType({key: freeze(item) for key, item in value.items()})
    if isinstance(value, list | tuple):
        return tuple(freeze(item) for item in value)
    return value


def thaw(value: Any) -> Any:
    """A plain, independent copy of frozen data: dicts and lists, for JSON."""
    if isinstance(value, Mapping):
        return {key: thaw(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [thaw(item) for item in value]
    return value


@dataclass(frozen=True, slots=True)
class ToolCall:
    """A request from the LLM to run one tool; its arguments are read-only."""

    id: str
    name: str
    arguments: Mapping[str, Any] = field(default_factory=dict, hash=False)

    def __post_init__(self) -> None:
        object.__setattr__(self, "arguments", freeze(self.arguments))

    @classmethod
    def from_api(cls, payload: Mapping[str, Any]) -> Self:
        """Read {"id": ..., "function": {"name": ..., "arguments": "<JSON>"}}."""
        function, call_id = payload["function"], payload["id"]
        try:
            arguments = json.loads(function["arguments"] or "{}")
        except json.JSONDecodeError as error:
            raise ValueError(f"tool call {call_id!r}: bad JSON arguments") from error
        if not isinstance(arguments, dict):
            raise ValueError(f"tool call {call_id!r}: arguments must be an object")
        return cls(call_id, function["name"], arguments)

    def arguments_dict(self) -> dict[str, Any]:
        """The arguments as a plain dict, safe to edit or serialize."""
        result: dict[str, Any] = thaw(self.arguments)
        return result


@dataclass(frozen=True, slots=True, kw_only=True)
class ToolResult:
    """The output of one tool call, sent back to the LLM."""

    call_id: str
    tool_name: str
    content: str
    is_error: bool = False

    def to_message(self) -> Message:
        prefix = "ERROR: " if self.is_error else ""
        return Message.tool(prefix + self.content, name=self.tool_name)
# [end:core]
