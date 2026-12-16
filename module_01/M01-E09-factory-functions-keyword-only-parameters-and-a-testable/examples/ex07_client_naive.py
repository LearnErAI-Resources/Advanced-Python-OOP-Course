"""A client with positional flags and environment access in __init__ (anti-pattern)."""

import os


class ChatClient:
    def __init__(self, api_key: str | None = None,
                 base_url: str = "https://llm.example.com/v1",
                 timeout_s: float = 30.0, max_retries: int = 3,
                 stream: bool = False, verbose: bool = False) -> None:
        self.api_key = api_key or os.environ["MINI_AGENT_API_KEY"]  # hidden input
        self.base_url, self.timeout_s, self.max_retries = base_url, timeout_s, max_retries
        self.stream, self.verbose = stream, verbose


# The author wanted streaming without logs; the flags are in the wrong order.
client = ChatClient("key-1", "https://llm.example.com/v1", 30, 3, False, True)
print(client.stream, client.verbose)          # -> False True

os.environ.pop("MINI_AGENT_API_KEY", None)   # simulate a fresh machine
try:
    ChatClient()                              # the test machine has no such variable
except KeyError as error:
    print(f"missing {error}")                 # -> missing 'MINI_AGENT_API_KEY'
