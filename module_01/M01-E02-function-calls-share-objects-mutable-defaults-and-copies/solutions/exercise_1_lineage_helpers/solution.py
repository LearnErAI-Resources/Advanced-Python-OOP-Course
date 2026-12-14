"""Fix the lineage helpers (REFERENCE SOLUTION)."""

from collections.abc import Sequence


def start_lineage(source: str, upstream: Sequence[str] | None = None) -> list[str]:
    """Return the upstream steps followed by "load:<source>"."""
    steps = [] if upstream is None else list(upstream)  # fresh list per call
    steps.append(f"load:{source}")
    return steps


def add_step(lineage: Sequence[str], step: str) -> list[str]:
    """Return a new lineage: ``lineage`` followed by ``step``."""
    return [*lineage, step]  # builds a new list; the input is untouched


def fork_lineage(lineage: Sequence[str], branches: int) -> list[list[str]]:
    """Return ``branches`` independent copies of ``lineage``."""
    return [list(lineage) for _ in range(branches)]  # one new list per branch
