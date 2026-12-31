"""Day 91 · Streaming batches

A generator can group values without storing the whole stream. The
final batch may be shorter.

Watch out: Dropping the final partial group loses data.

Try it: Try an empty iterable and a batch size of one.
"""

from itertools import islice


def batches(values, size):
    if size < 1:
        raise ValueError("Positive size required")
    stream = iter(values)
    while batch := list(islice(stream, size)):
        yield batch


print(list(batches(range(7), 3)))
