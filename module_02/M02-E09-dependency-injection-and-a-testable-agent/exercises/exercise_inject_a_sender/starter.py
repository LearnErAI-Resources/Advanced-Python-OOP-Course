"""Inject a sender into the agent and swap in a fake (STARTER).

The given block is the earlier agent code, unchanged: Message, ConversationMemory
v2, ChatClient (HTTP settings only) and the tool models. Agent is the earlier agent
plus a new method, ask(), which sends the request itself with urllib: a
concrete dependency built inside the method. No test can run it offline.

Your task: invert and inject that dependency.

- Agent(*, memory, client, model, tools, send): send is required and
  keyword-only, a Callable[[dict[str, Any]], dict[str, Any]]. It receives the
  dict returned by build_request() and returns the decoded JSON response.
- ask(user_text) -> str: build_request(user_text) (which records the user
  message), then send(request), then read
  response["choices"][0]["message"]["content"], record it with
  record_reply() and return it.
- If send() raises, the exception propagates unchanged: the user message
  stays recorded and no assistant reply is recorded.
- ScriptedSender(replies): a hand-written fake. send(request) appends the
  request to self.requests and returns the next reply in the
  chat-completions shape {"choices": [{"message": {"role": "assistant",
  "content": reply}}]}.
- Move the urllib code into http_send(request) -> dict[str, Any], the real
  sender, and write the composition root build_agent(*, api_key,
  model="small-chat") -> Agent: a memory with the system message "Be
  concise.", ChatClient(api_key=api_key), no tools, send=http_send.
- Keep ChatClient, the memory, the tools, build_request(), record_reply()
  and run_tool() exactly as given.
"""

import json
import urllib.request
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Literal, Self

Role = Literal["system", "user", "assistant", "tool"]
ToolFunction = Callable[..., str]


# --- Given: Message (reduced) ---------------------------------
@dataclass(frozen=True, slots=True)
class Message:
    role: Role
    content: str
    name: str | None = field(default=None, kw_only=True)

    @classmethod
    def system(cls, content: str) -> Self:
        return cls("system", content)

    @classmethod
    def user(cls, content: str) -> Self:
        return cls("user", content)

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


# --- Given: ConversationMemory v2 ----------------------------
class ConversationMemory:
    """Invariants: session_id is a non-blank str that never changes; every item
    is a Message; at most one system message, and only at position 0."""

    def __init__(self, session_id: str, messages: Iterable[Message] = ()) -> None:
        if not isinstance(session_id, str):
            raise TypeError(f"expected a str, got {type(session_id).__name__}")
        if not session_id.strip():
            raise ValueError("session_id is empty")
        self._session_id = session_id
        candidates = tuple(messages)
        for position, message in enumerate(candidates):
            self._check(message, position)
        self._messages = candidates

    @property
    def session_id(self) -> str:
        return self._session_id

    @property
    def system_prompt(self) -> Message | None:
        if self._messages and self._messages[0].role == "system":
            return self._messages[0]
        return None

    @staticmethod
    def _check(message: Message, position: int) -> None:
        if not isinstance(message, Message):
            raise TypeError(f"expected a Message, got {type(message).__name__}")
        if message.role == "system" and position != 0:
            raise ValueError("a system message is only allowed first")

    def add(self, message: Message) -> None:
        self._check(message, len(self._messages))
        self._messages = (*self._messages, message)

    def history(self) -> tuple[Message, ...]:
        return self._messages

    def fork(self, session_id: str) -> Self:
        return type(self)(session_id, self._messages)


# --- Given: ChatClient ---------------------------------------
class ChatClient:
    """HTTP settings of one LLM API client (no network call)."""

    base_url_default = "https://llm.example.com/v1"
    default_headers = MappingProxyType({"Content-Type": "application/json"})

    def __init__(self, *, api_key: str, base_url: str = base_url_default,
                 timeout_s: float = 30.0, max_retries: int = 3,
                 stream: bool = False) -> None:
        if not api_key:
            raise ValueError("api_key is empty")
        self.base_url = base_url
        self.timeout_s, self.max_retries = timeout_s, max_retries
        self.stream = stream
        self.headers = {**self.default_headers, "Authorization": f"Bearer {api_key}"}


# --- Given: ToolSpec, ToolCall, ToolResult (reduced) ----------
@dataclass(frozen=True, slots=True, kw_only=True)
class ToolSpec:
    name: str
    description: str
    parameters: Mapping[str, Any] = field(default_factory=dict, hash=False)

    def to_api(self) -> dict[str, Any]:
        schema = dict(self.parameters) or {"type": "object", "properties": {}}
        return {"type": "function",
                "function": {"name": self.name, "description": self.description,
                             "parameters": schema}}


@dataclass(frozen=True, slots=True)
class ToolCall:
    id: str
    name: str
    arguments: Mapping[str, Any] = field(default_factory=dict, hash=False)

    def arguments_dict(self) -> dict[str, Any]:
        copied: dict[str, Any] = json.loads(json.dumps(dict(self.arguments)))
        return copied                        # a deep copy


@dataclass(frozen=True, slots=True, kw_only=True)
class ToolResult:
    call_id: str
    tool_name: str
    content: str
    is_error: bool = False

    def to_message(self) -> Message:
        prefix = "ERROR: " if self.is_error else ""
        return Message.tool(prefix + self.content, name=self.tool_name)


# --- Your work --------------------------------------------------------------
class Agent:
    """A chat agent composed of a memory, a client and tools (no network call)."""

    def __init__(self, *, memory: ConversationMemory, client: ChatClient, model: str,
                 tools: Iterable[tuple[ToolSpec, ToolFunction]]) -> None:
        self._memory = memory                # has-a: the conversation
        self._client = client                # has-a: the API settings
        self._model = model
        self._tools: dict[str, tuple[ToolSpec, ToolFunction]] = {}
        for spec, function in tools:         # indexed by tool name
            if spec.name in self._tools:
                raise ValueError(f"duplicate tool name: {spec.name!r}")
            self._tools[spec.name] = (spec, function)

    def history(self) -> tuple[Message, ...]:
        return self._memory.history()        # read-only delegation

    def build_request(self, user_text: str) -> dict[str, Any]:
        self._memory.add(Message.user(user_text))   # the memory checks its rules
        body: dict[str, Any] = {
            "model": self._model,
            "messages": [message.to_dict() for message in self._memory.history()],
        }
        if self._tools:
            body["tools"] = [spec.to_api() for spec, _ in self._tools.values()]
        return {"url": f"{self._client.base_url}/chat/completions",
                "headers": dict(self._client.headers), "json": body}

    def record_reply(self, text: str) -> None:
        self._memory.add(Message.assistant(text))

    def run_tool(self, call: ToolCall) -> ToolResult:
        entry = self._tools.get(call.name)
        if entry is None:
            result = ToolResult(call_id=call.id, tool_name=call.name,
                                content=f"unknown tool {call.name!r}", is_error=True)
        else:
            _, function = entry
            output = function(**call.arguments_dict())  # a tool error propagates
            result = ToolResult(call_id=call.id, tool_name=call.name, content=output)
        self._memory.add(result.to_message())
        return result

    def ask(self, user_text: str) -> str:
        request = self.build_request(user_text)
        http_request = urllib.request.Request(              # built inside: hidden
            request["url"], data=json.dumps(request["json"]).encode(),
            headers=request["headers"], method="POST")
        response = json.loads(urllib.request.urlopen(http_request).read())
        text: str = response["choices"][0]["message"]["content"]
        self.record_reply(text)
        return text
