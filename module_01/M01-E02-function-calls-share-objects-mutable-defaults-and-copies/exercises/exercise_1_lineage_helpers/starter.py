"""Fix the lineage helpers (STARTER - contains bugs).

A lineage is the ordered list of steps a dataset went through, for example
["load:orders.csv", "dedupe", "normalize"]. These helpers build lineages in
the ingest pipeline. Since they were deployed, unrelated datasets share steps
and callers see their own lineage change behind their back.
"""


def start_lineage(source: str, upstream: list[str] = []) -> list[str]:
    """Return the upstream steps followed by "load:<source>"."""
    upstream.append(f"load:{source}")
    return upstream


def add_step(lineage: list[str], step: str) -> list[str]:
    """Return a new lineage: ``lineage`` followed by ``step``."""
    lineage += [step]
    return lineage


def fork_lineage(lineage: list[str], branches: int) -> list[list[str]]:
    """Return ``branches`` independent copies of ``lineage``."""
    return [lineage] * branches
