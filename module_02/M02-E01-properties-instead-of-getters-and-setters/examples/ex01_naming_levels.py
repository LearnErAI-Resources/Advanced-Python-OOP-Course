"""Three naming levels: public, _internal and __mangled."""


class ExportJob:
    """Writes a batch of rows to a destination."""

    def __init__(self, destination: str) -> None:
        self.destination = destination   # public: part of the API
        self._written = 0                # internal: "do not touch", by convention
        self.__attempts = 0              # mangled: renamed to _ExportJob__attempts

    def write(self, rows: list[dict[str, object]]) -> None:
        self.__attempts += 1             # inside the class, the short name works
        self._written += len(rows)


job = ExportJob("s3://exports/orders")
job.write([{"id": 1}, {"id": 2}])
print(sorted(vars(job)))  # -> ['_ExportJob__attempts', '_written', 'destination']
print(job._written)                      # -> 2
print(hasattr(job, "__attempts"))        # -> False
print(job._ExportJob__attempts)          # -> 1
