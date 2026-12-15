"""An instance attribute shadows a class attribute of the same name."""


class RetryingStep:
    max_retries = 3


step = RetryingStep()
step.max_retries = 0
print(step.max_retries)                  # -> 0

del step.max_retries                     # removes the instance entry only
print(step.max_retries)                  # -> 3
print(vars(step))                        # -> {}


class Report:
    def summary(self) -> str:
        return "3 rows rejected"


report = Report()
report.summary = "draft"                 # anti-pattern: data hides the method
print(report.summary)                    # -> draft
