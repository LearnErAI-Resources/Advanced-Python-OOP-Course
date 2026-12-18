"""Frozen Message and ToolCall models (STARTER - contains bugs).

``mini_agent`` exchanges messages and tool calls with an LLM API. They are
shared between the memory, the prompt builder and the tool runner, so they
must be immutable values. ``ToolCall.from_api`` reads the format the API
returns: {"id": "call_1", "function": {"name": "...", "arguments": "<JSON>"}}.
"""

import json
from dataclasses import dataclass
from typing import Any


@dataclass
class Message:
    """One chat message."""

    role: str
    content: str
    name: str | None = None


@dataclass
class ToolCall:
    """A request from the LLM to run one tool."""

    id: str
    name: str
    arguments: dict[str, Any]

    @classmethod
    def from_api(cls, payload: dict[str, Any]) -> ToolCall:
        function = payload["function"]
        arguments = json.loads(function["arguments"])
        return ToolCall(payload["id"], function["name"], arguments)


@dataclass
class ToolResult:
    """The output of one tool call, sent back to the LLM."""

    call_id: str
    tool_name: str
    content: str
    is_error: bool = False

    def to_message(self) -> Message:
        return Message("tool", self.content)
