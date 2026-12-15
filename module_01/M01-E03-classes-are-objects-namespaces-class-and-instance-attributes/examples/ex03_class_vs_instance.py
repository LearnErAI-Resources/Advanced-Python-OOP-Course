"""Reading falls back to the class; assigning always writes to the instance."""


class RetryingStep:
    max_retries = 3                          # one value, stored on the class


load = RetryingStep()
train = RetryingStep()

RetryingStep.max_retries = 5                 # change the class attribute
print(load.max_retries, train.max_retries)   # -> 5 5

train.max_retries = 1                        # new instance attribute
print(load.max_retries, train.max_retries)   # -> 5 1
print(vars(load), vars(train))               # -> {} {'max_retries': 1}
print(RetryingStep.max_retries)              # -> 5
