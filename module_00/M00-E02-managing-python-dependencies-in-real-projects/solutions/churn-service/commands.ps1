# 2. A developer's machine: everything (dev includes test).
uv sync

# 3. The CI test job: the service's dependencies + test.
uv sync --locked --no-dev --group test
uv run --locked --no-dev --group test pytest

# 4. The production image: the service's dependencies only.
uv sync --locked --no-dev

# 5. Fail the CI job when uv.lock no longer matches pyproject.toml.
uv lock --check
