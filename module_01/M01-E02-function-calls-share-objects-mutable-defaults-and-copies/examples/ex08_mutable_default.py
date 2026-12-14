"""A default value is created once, when `def` runs."""


def log_step(step: str, steps: list[str] = []) -> list[str]:  # anti-pattern
    steps.append(step)
    return steps


print(log_step("load"))            # -> ['load']
print(log_step("load"))            # -> ['load', 'load']
print(log_step.__defaults__)       # -> (['load', 'load'],)


def log_step_fixed(step: str, steps: list[str] | None = None) -> list[str]:
    steps = [] if steps is None else list(steps)  # a fresh list per call
    steps.append(step)
    return steps


print(log_step_fixed("load"))      # -> ['load']
print(log_step_fixed("load"))      # -> ['load']
