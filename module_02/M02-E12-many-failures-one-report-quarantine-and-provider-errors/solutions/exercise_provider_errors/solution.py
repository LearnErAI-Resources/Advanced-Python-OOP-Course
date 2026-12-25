"""Provider errors for mini_agent (SOLUTION).

The earlier agent code with a domain error hierarchy: the HTTP adapter translates
transport errors through the pure error_from_status(); ask() translates a
malformed response. The memory contract is unchanged.
"""

import json
import math
import urllib.error
import urllib.request
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, ClassVar, Literal, Self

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
# [start:errors]
class AgentError(Exception):
    """Root of mini_agent's errors."""


class ProviderError(AgentError):
    """The LLM provider failed; transient says whether a later retry may work."""

    transient: ClassVar[bool] = False

    def __init__(self, message: str, *, status: int | None = None) -> None:
        super().__init__(message)
        self.status = status


class RateLimitError(ProviderError):
    transient = True

    def __init__(self, message: str, *, status: int | None = 429,
                 retry_after: float | None = None) -> None:
        super().__init__(message, status=status)
        self.retry_after = retry_after


class ProviderUnavailable(ProviderError):
    transient = True


class AuthenticationError(ProviderError):
    pass


class InvalidResponse(ProviderError):
    pass
# [end:errors]


# [start:mapping]
def parse_retry_after(value: str | None) -> float | None:
    """Delay-seconds only; the HTTP-date form is out of scope."""
    if value is None:
        return None
    try:
        seconds = float(value)
    except ValueError:
        return None
    return seconds if math.isfinite(seconds) and seconds >= 0 else None


def error_from_status(status: int, headers: Mapping[str, str]) -> ProviderError:
    """Pure mapping from an HTTP status to a domain error: testable offline."""
    message = f"provider returned HTTP {status}"
    if status == 429:
        names = {name.lower(): value for name, value in headers.items()}
        return RateLimitError(message, status=status,     # header names ignore case
                              retry_after=parse_retry_after(names.get("retry-after")))
    if status in (401, 403):
        return AuthenticationError(message, status=status)
    if 500 <= status <= 599:
        return ProviderUnavailable(message, status=status)
    return ProviderError(message, status=status)
# [end:mapping]


# --- The agent's code; ask() and http_send() now translate errors ---------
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

    # [start:ask]
    def ask(self, user_text: str) -> str:
        request = self.build_request(user_text)    # records the user message (2.4)
        response = self._send(request)             # a ProviderError propagates as is
        try:
            text = response["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as error:
            raise InvalidResponse("unexpected response shape") from error
        if not isinstance(text, str):
            raise InvalidResponse("reply content is not text")
        self.record_reply(text)                    # reached only on success
        return text
    # [end:ask]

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


# [start:adapter]
def http_send(request: Request) -> Response:
    """The real sender: urllib errors become ProviderError subclasses here."""
    http_request = urllib.request.Request(
        request["url"], data=json.dumps(request["json"]).encode(),
        headers=request["headers"], method="POST")
    try:
        with urllib.request.urlopen(http_request) as response:
            payload: Response = json.loads(response.read())
    except urllib.error.HTTPError as error:          # first: a subclass of URLError
        raise error_from_status(error.code, dict(error.headers.items())) from error
    except (urllib.error.URLError, TimeoutError) as error:
        raise ProviderUnavailable(f"provider unreachable: {error}") from error
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise InvalidResponse("response body is not JSON") from error
    return payload
# [end:adapter]


def build_agent(*, api_key: str, model: str = "small-chat") -> Agent:
    """Composition root: the only place that chooses the real sender."""
    memory = ConversationMemory("main", [Message.system("Be concise.")])
    return Agent(memory=memory, client=ChatClient(api_key=api_key), model=model,
                 tools=[], send=http_send)
