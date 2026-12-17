"""An operator must mean what a reader expects; otherwise, name the method."""


class Pipeline:
    def __init__(self) -> None:
        self.steps: list[str] = []

    def __rshift__(self, step: str) -> Pipeline:  # anti-pattern: >> that mutates
        self.steps.append(step)
        return self

    def then(self, step: str) -> Pipeline:        # the name says what happens
        self.steps.append(step)
        return self


base = Pipeline()
extended = base >> "load" >> "clean"
print(base.steps)                  # -> ['load', 'clean']
print(extended is base)            # -> True

named = Pipeline().then("load").then("clean")
print(named.steps == extended.steps)  # -> True
