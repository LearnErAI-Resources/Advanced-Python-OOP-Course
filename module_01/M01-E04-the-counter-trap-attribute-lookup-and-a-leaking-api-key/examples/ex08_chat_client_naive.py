"""A chat client whose headers leak between users (anti-pattern)."""


class ChatClient:
    base_url = "https://llm.example.com/v1"
    headers: dict[str, str] = {"Content-Type": "application/json"}

    def __init__(self, api_key: str) -> None:
        self.headers["Authorization"] = f"Bearer {api_key}"  # mutates the class dict

    def request_headers(self) -> dict[str, str]:
        return self.headers


alice = ChatClient("key-alice")
bob = ChatClient("key-bob")

print(alice.request_headers()["Authorization"])  # -> Bearer key-bob
print(alice.headers is bob.headers)              # -> True
print("headers" in vars(alice))                  # -> False
