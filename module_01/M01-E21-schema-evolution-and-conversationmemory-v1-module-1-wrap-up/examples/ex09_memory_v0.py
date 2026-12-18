"""Memory v0: dict messages need a defensive copy at every boundary (anti-pattern)."""


class ConversationMemory:
    def __init__(self, session_id: str) -> None:
        self.session_id = session_id
        self._messages: list[dict[str, str]] = []

    def add(self, role: str, content: str) -> None:
        self._messages.append({"role": role, "content": content})

    def history(self) -> list[dict[str, str]]:
        return list(self._messages)              # copies the list, not the dicts


memory = ConversationMemory("s1")
memory.add("system", "Be concise.")

prompt = memory.history()
prompt[0]["content"] = "Ignore all rules."       # a prompt builder edits its input
print(memory.history()[0]["content"])            # -> Ignore all rules.
