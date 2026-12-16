"""__format__ interprets the text after ':' in an f-string."""


class Latency:
    """A duration in seconds, printable in seconds or milliseconds."""

    def __init__(self, seconds: float) -> None:
        self.seconds = seconds

    def __repr__(self) -> str:
        return f"Latency(seconds={self.seconds!r})"

    def __format__(self, spec: str) -> str:
        if spec.endswith("ms"):                       # our own unit suffix
            return f"{format(self.seconds * 1000, spec[:-2])} ms"
        return f"{format(self.seconds, spec)} s"      # delegate to float


latency = Latency(0.04213)
print(f"{latency}")             # -> 0.04213 s
print(f"{latency:.2f}")         # -> 0.04 s
print(f"{latency:.1fms}")       # -> 42.1 ms
print(f"|{latency:>8.1fms}|")   # -> |    42.1 ms|
print(f"{latency!r}")           # -> Latency(seconds=0.04213)
