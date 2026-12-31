"""Day 59 · Counting calls

A closure can hold state for one decorated function. wraps preserves
the original name.

Watch out: Forgetting to return the result makes the caller receive
None.

Try it: Decorate a second function and compare independent counts.
"""

from functools import wraps


def counted(fn):
    @wraps(fn)
    def call(*args, **kwargs):
        call.count += 1
        return fn(*args, **kwargs)

    call.count = 0
    return call


@counted
def double(n):
    return n * 2


print(double(2), double(n=5), double.count, double.__name__)
