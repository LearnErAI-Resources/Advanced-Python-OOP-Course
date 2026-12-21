"""A validated RetryPolicy (STARTER).

Every client of mini_agent and every reader of ingest that calls a remote
service reads its retry settings from a RetryPolicy. Today the class accepts
anything: a negative number of retries, a negative delay, or a base delay
larger than the maximum delay. The code that will use these settings
(computing the delays, retrying) comes later in the course; this exercise is only
about keeping the settings valid.

Your task: turn the three attributes into properties so that every way of
setting them is validated, during construction and afterwards:

- max_retries: an int >= 0; a bool is rejected.
- base_delay_s and max_delay_s: numbers >= 0 (int or float, not bool, not NaN).
- base_delay_s <= max_delay_s, checked whichever of the two changes.
- A wrong type (bool, str, a float for max_retries) raises TypeError; a value
  of the right type that breaks a rule raises ValueError. A rejected update
  leaves the object unchanged.
- Use one shared validation method.
"""


class RetryPolicy:
    """Retry settings of a remote call: how many retries, and the delay bounds."""

    def __init__(self, *, max_retries: int = 3, base_delay_s: float = 0.5,
                 max_delay_s: float = 30.0) -> None:
        self.max_retries = max_retries
        self.base_delay_s = base_delay_s
        self.max_delay_s = max_delay_s

    def __repr__(self) -> str:
        return (f"RetryPolicy(max_retries={self.max_retries}, "
                f"base_delay_s={self.base_delay_s}, max_delay_s={self.max_delay_s})")
