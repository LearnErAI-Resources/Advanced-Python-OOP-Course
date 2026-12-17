"""No single natural order? Sort with a key instead of defining __lt__."""

from operator import attrgetter


class ExperimentRun:
    def __init__(self, name: str, accuracy: float, latency_ms: int) -> None:
        self.name, self.accuracy, self.latency_ms = name, accuracy, latency_ms


runs = [ExperimentRun("bert", 0.91, 120), ExperimentRun("lstm", 0.88, 35),
        ExperimentRun("gpt", 0.93, 480), ExperimentRun("t5", 0.91, 90)]

by_accuracy = sorted(runs, key=attrgetter("accuracy"), reverse=True)
print([run.name for run in by_accuracy])           # -> ['gpt', 'bert', 't5', 'lstm']

fastest = sorted(runs, key=attrgetter("latency_ms"))
print([run.name for run in fastest])               # -> ['lstm', 't5', 'bert', 'gpt']

# Best accuracy first, then the lowest latency to break ties:
ranked = sorted(runs, key=lambda run: (-run.accuracy, run.latency_ms))
print([run.name for run in ranked])                # -> ['gpt', 't5', 'bert', 'lstm']
