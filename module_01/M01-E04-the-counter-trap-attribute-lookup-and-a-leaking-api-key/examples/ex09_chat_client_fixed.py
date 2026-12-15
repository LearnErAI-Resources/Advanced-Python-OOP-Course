"""Immutable defaults on the class; per-client state on the instance."""

from types import MappingProxyType


class ChatClient:
    """HTTP settings of one LLM API client (no network call in this example)."""

    base_url = "https://llm.example.com/v1"      # immutable: safe to share
    default_headers = MappingProxyType({"Content-Type": "application/json"})

    def __init__(self, api_key: str) -> None:
        self.headers = {**self.default_headers, "Authorization": f"Bearer {api_key}"}

    def request_headers(self) -> dict[str, str]:
        return dict(self.headers)                 # a copy, never the stored dict


alice = ChatClient("key-alice")
bob = ChatClient("key-bob")
print(alice.request_headers()["Authorization"])  # -> Bearer key-alice
print(alice.headers is bob.headers)              # -> False

try:
    ChatClient.default_headers["X-Debug"] = "1"  # the shared default is read-only
except TypeError as error:
    print(type(error).__name__)                  # -> TypeError
