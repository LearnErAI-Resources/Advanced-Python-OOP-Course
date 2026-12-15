"""Fix the IngestionJob counter and defaults (REFERENCE SOLUTION)."""


class IngestionJob:
    """One run of the ingest pipeline over a source file."""

    jobs_created = 0      # shared counter: always written through the class
    status = "pending"    # immutable default: safe as a class attribute

    def __init__(self, source: str) -> None:
        IngestionJob.jobs_created += 1
        self.job_number = IngestionJob.jobs_created
        self.source = source
        self.errors: list[str] = []  # mutable state: one list per job

    def record_error(self, message: str) -> None:
        """Remember one validation error for this job."""
        self.errors.append(message)

    def finish(self) -> None:
        """Set the final status: "failed" if this job has errors, else "done"."""
        self.status = "failed" if self.errors else "done"  # instance attribute
