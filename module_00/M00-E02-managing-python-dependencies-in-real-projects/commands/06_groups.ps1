# Your machine: the project's dependencies, plus the default group, dev.
uv sync

# The CI test job: dependencies + test, exactly as locked.
uv sync --locked --no-dev --group test
uv run --locked --no-dev --group test pytest -q

# The production image: the project's dependencies only.
uv sync --locked --no-dev

# Every group at once, for example to check that they all install.
uv sync --all-groups
