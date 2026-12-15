"""`self.created += 1` writes an instance attribute; the class counter never moves."""


class Job:
    created = 0                          # meant as a counter shared by all jobs

    def __init__(self) -> None:
        self.created += 1                # anti-pattern: reads class, writes instance


jobs = [Job(), Job()]
print(Job.created)                       # -> 0
print(vars(jobs[1]))                     # -> {'created': 1}


class CountedJob:
    created = 0

    def __init__(self) -> None:
        CountedJob.created += 1          # reads and writes the class attribute


counted = [CountedJob(), CountedJob()]
print(CountedJob.created)                # -> 2
print(vars(counted[1]))                  # -> {}
