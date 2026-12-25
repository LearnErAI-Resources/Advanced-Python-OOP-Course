"""Provider errors for mini_agent (STARTER).

Everything below is the earlier agent code, unchanged. When the provider fails,
callers receive raw urllib errors, or a KeyError when the response body has
an unexpected shape: they cannot tell "retry later" from "fix your key" from
"report a provider bug".

Your task (names fixed by the course):

- AgentError(Exception): the root of mini_agent's errors.
- ProviderError(AgentError): __init__(message, *, status=None) stores status;
  class attribute transient = False.
- RateLimitError(ProviderError): transient = True; also retry_after
  (float | None), keyword argument, default None.
- ProviderUnavailable(ProviderError): transient = True.
- AuthenticationError(ProviderError) and InvalidResponse(ProviderError).
- parse_retry_after(value) -> float | None: a non-negative number of seconds
  ("2.5" -> 2.5); None for a missing value, a negative number or anything
  else, including the HTTP-date form (out of scope here).
- error_from_status(status, headers) -> ProviderError, a pure function:
  429 -> RateLimitError (retry_after from the "Retry-After" header),
  401 and 403 -> AuthenticationError, 500-599 -> ProviderUnavailable,
  any other status -> ProviderError; status is set on every error.
- http_send translates, with from: HTTPError -> error_from_status(code,
  headers); URLError and TimeoutError -> ProviderUnavailable; a body that is
  not JSON (or not UTF-8) -> InvalidResponse. Catch HTTPError before
  URLError: HTTPError is a subclass of URLError.
- Agent.ask: a response without choices[0]["message"]["content"] as a str
  raises InvalidResponse, chained to the original error when there is one.
- Keep the agent's contract: build_request() records the user message
  before send(); when send() raises, the same exception propagates, the user
  message stays and no reply is recorded: the exchange is incomplete.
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


# --- The agent's code: ask() and http_send() are yours to change ----------
Request = dict[str, Any]
Response = dict[str, Any]
Sender = Callable[[Request], Response]


class Agent:
    """A chat agent composed of a memory, a client, tools and a sender."""

    def __init__(self, *, memory: ConversationMemory, client: ChatClient, model: str,
                 tools: Iterable[tuple[ToolSpec, ToolFunction]], send: Sender) -> None:
        self._memory = memory                # has-a: the conversation
        self._client = client                # has-a: the API settings
        self._model = model
        self._send = send                    # injected: how requests travel
        self._tools: dict[str, tuple[ToolSpec, ToolFunction]] = {}
        for spec, function in tools:         # indexed by tool name
            if spec.name in self._tools:
                raise ValueError(f"duplicate tool name: {spec.name!r}")
            self._tools[spec.name] = (spec, function)

    def ask(self, user_text: str) -> str:
        request = self.build_request(user_text)    # records the user message
        response = self._send(request)             # if it raises, no reply is recorded
        text: str = response["choices"][0]["message"]["content"]
        self.record_reply(text)
        return text

    # --- Unchanged from the given agent ---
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


class ScriptedSender:
    """A fake sender: returns canned replies and keeps every request it received."""

    def __init__(self, replies: Iterable[str]) -> None:
        self._replies = list(replies)
        self.requests: list[Request] = []

    def send(self, request: Request) -> Response:
        self.requests.append(request)
        reply = self._replies.pop(0)
        return {"choices": [{"message": {"role": "assistant", "content": reply}}]}


def http_send(request: Request) -> Response:
    """The real sender: one POST with urllib."""
    http_request = urllib.request.Request(
        request["url"], data=json.dumps(request["json"]).encode(),
        headers=request["headers"], method="POST")
    with urllib.request.urlopen(http_request) as response:
        payload: Response = json.loads(response.read())
    return payload


def build_agent(*, api_key: str, model: str = "small-chat") -> Agent:
    """Composition root: the only place that chooses the real sender."""
    memory = ConversationMemory("main", [Message.system("Be concise.")])
    return Agent(memory=memory, client=ChatClient(api_key=api_key), model=model,
                 tools=[], send=http_send)
