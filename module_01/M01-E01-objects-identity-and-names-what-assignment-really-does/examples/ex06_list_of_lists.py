"""`[[]] * n` repeats one reference, not one list per slot."""

shards = [[]] * 3                # anti-pattern: three references to ONE list
shards[0].append("order-1")
print(shards)                    # -> [['order-1'], ['order-1'], ['order-1']]
print(shards[0] is shards[2])    # -> True

shards = [[] for _ in range(3)]  # the fix: the expression runs three times
shards[0].append("order-1")
print(shards)                    # -> [['order-1'], [], []]
print(shards[0] is shards[2])    # -> False
