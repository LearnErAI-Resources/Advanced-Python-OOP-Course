"""Keyword-only __init__ for explicit calls; from_env() for configuration."""

from collections.abc import Mapping
from types import MappingProxyType
from typing import Self

TRUE_WORDS = frozenset({"1", "true", "yes", "on"})


class ChatClient:
    """HTTP settings of one LLM API client (no network call in this example)."""

    base_url_default = "https://llm.example.com/v1"
    default_headers = MappingProxyType({"Content-Type": "application/json"})

    # The default below is read once, while the class body runs.
    def __init__(self, *, api_key: str, base_url: str = base_url_default,
                 timeout_s: float = 30.0, max_retries: int = 3,
                 stream: bool = False) -> None:
        if not api_key:
            raise ValueError("api_key is empty")
        self.base_url, self.timeout_s, self.max_retries = base_url, timeout_s, max_retries
        self.stream = stream
        self.headers = {**self.default_headers, "Authorization": f"Bearer {api_key}"}

    @classmethod
    def from_env(cls, environ: Mapping[str, str], *,
                 prefix: str = "MINI_AGENT_") -> Self:
        """Build a client from variables such as MINI_AGENT_API_KEY."""
        key = environ.get(prefix + "API_KEY")
        if key is None:
            raise ValueError(f"missing {prefix}API_KEY")
        return cls(api_key=key,
                   base_url=environ.get(prefix + "BASE_URL", cls.base_url_default),
                   timeout_s=float(environ.get(prefix + "TIMEOUT_S", "30")),
                   stream=environ.get(prefix + "STREAM", "").lower() in TRUE_WORDS)


client = ChatClient(api_key="key-1", stream=True)
print(client.stream, client.timeout_s)        # -> True 30.0

env = {"MINI_AGENT_API_KEY": "key-2", "MINI_AGENT_TIMEOUT_S": "5"}
print(ChatClient.from_env(env).timeout_s)     # -> 5.0
# In production: ChatClient.from_env(os.environ)
