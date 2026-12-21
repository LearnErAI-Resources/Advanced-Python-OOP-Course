"""Java-style getters and setters in Python (anti-pattern)."""


class SamplingParams:
    def __init__(self, model: str, temperature: float) -> None:
        self._model = model
        self._temperature = temperature

    def get_model(self) -> str:
        return self._model

    def get_temperature(self) -> float:
        return self._temperature

    def set_temperature(self, value: float) -> None:
        self._temperature = value        # no rule: the setter adds nothing


params = SamplingParams("small-chat", 0.7)
params.set_temperature(params.get_temperature() + 0.1)
print(round(params.get_temperature(), 1))    # -> 0.8
