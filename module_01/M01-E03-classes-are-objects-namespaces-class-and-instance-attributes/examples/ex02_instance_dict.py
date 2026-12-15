"""Instance attributes live in the instance's __dict__."""


class IngestionStep:
    kind = "transform"

    def __init__(self, name: str) -> None:
        self.name = name


step = IngestionStep("dedupe")
print(vars(step))                        # -> {'name': 'dedupe'}
print(vars(step) is step.__dict__)       # -> True

step.retries = 3                         # any assignment adds an entry
print(vars(step))                        # -> {'name': 'dedupe', 'retries': 3}

print("kind" in vars(step))              # -> False
print("kind" in vars(IngestionStep))     # -> True
