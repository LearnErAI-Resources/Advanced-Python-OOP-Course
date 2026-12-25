"""Reading the clock inside a function makes it untestable at a given time."""

from datetime import UTC, datetime, time


def in_maintenance_window() -> bool:
    """Hidden dependency: the answer depends on when the test runs."""
    return time(2, 0) <= datetime.now(UTC).time() < time(4, 0)


def in_maintenance_window_at(now: datetime) -> bool:
    """The time is a parameter: every case can be tested, today."""
    return time(2, 0) <= now.time() < time(4, 0)


print(in_maintenance_window_at(datetime(2026, 11, 1, 2, 30, tzinfo=UTC)))   # -> True
print(in_maintenance_window_at(datetime(2026, 11, 1, 4, 0, tzinfo=UTC)))    # -> False
