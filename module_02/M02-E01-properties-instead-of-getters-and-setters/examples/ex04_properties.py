"""Three kinds of property: read-only, validated setter, computed."""


class SamplingParams:
    def __init__(self, model: str, temperature: float = 0.7) -> None:
        self._model = model
        self.temperature = temperature   # goes through the setter below

    @property
    def model(self) -> str:              # read-only: no setter
        return self._model

    @property
    def temperature(self) -> float:
        return self._temperature

    @temperature.setter
    def temperature(self, value: float) -> None:
        if not 0.0 <= value <= 2.0:
            raise ValueError(f"temperature must be in [0, 2], got {value}")
        self._temperature = value

    @property
    def is_deterministic(self) -> bool:  # computed from the state, never stored
        return self.temperature == 0.0


params = SamplingParams("small-chat")
params.temperature = 0.0
print(params.temperature, params.is_deterministic)  # -> 0.0 True
try:
    params.temperature = 3.5
except ValueError as error:
    print(error)                 # -> temperature must be in [0, 2], got 3.5
try:
    params.model = "big-chat"
except AttributeError as error:
    print(error)  # -> property 'model' of 'SamplingParams' object has no setter
