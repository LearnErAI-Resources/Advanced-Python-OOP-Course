"""@dataclass writes __init__, __repr__ and __eq__ from the annotated fields."""

from dataclasses import dataclass


@dataclass
class TrainingRun:
    name: str
    epochs: int
    learning_rate: float = 0.001        # a default: later fields need one too


run = TrainingRun("bert-base", 3)
print(run)              # -> TrainingRun(name='bert-base', epochs=3, learning_rate=0.001)
print(run == TrainingRun("bert-base", 3, 0.001))   # -> True
print(TrainingRun.__hash__)                         # -> None

run.epochs = 5                          # mutable unless frozen=True
print(run.epochs)                       # -> 5
