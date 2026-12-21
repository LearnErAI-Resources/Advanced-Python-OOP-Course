"""A setter that assigns to its own property calls itself forever (anti-pattern)."""


class SamplingParams:
    def __init__(self, temperature: float) -> None:
        self.temperature = temperature

    @property
    def temperature(self) -> float:
        return self.temperature          # calls this getter again

    @temperature.setter
    def temperature(self, value: float) -> None:
        if not 0.0 <= value <= 2.0:
            raise ValueError(f"temperature must be in [0, 2], got {value}")
        self.temperature = value         # calls this setter again


try:
    SamplingParams(0.7)
except RecursionError as error:
    print(type(error).__name__)          # -> RecursionError
