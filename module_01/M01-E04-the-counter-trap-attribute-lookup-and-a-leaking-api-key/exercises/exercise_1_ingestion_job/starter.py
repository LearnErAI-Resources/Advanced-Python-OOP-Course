"""Fix the IngestionJob counter and defaults (STARTER - contains bugs).

An ``IngestionJob`` is one run of the ingest pipeline over a source file.
Operators report that every job is "job 1", that ``IngestionJob.jobs_created``
stays at 0, and that a job fails because of another job's errors.
"""


class IngestionJob:
    """One run of the ingest pipeline over a source file."""

    jobs_created = 0
    status = "pending"
    errors: list[str] = []

    def __init__(self, source: str) -> None:
        self.source = source
        self.jobs_created += 1
        self.job_number = self.jobs_created

    def record_error(self, message: str) -> None:
        """Remember one validation error for this job."""
        self.errors.append(message)

    def finish(self) -> None:
        """Set the final status: "failed" if this job has errors, else "done"."""
        self.status = "failed" if self.errors else "done"
