"""Day 71 · Inspect a signature

inspect.signature reveals defaults and keyword-only parameters without
running the function.

Watch out: Calling a function just to inspect it can trigger side
effects.

Try it: Try binding the second argument positionally.
"""

from inspect import signature


def log(day, *, minutes=25):
    return day, minutes


sig = signature(log)
bound = sig.bind(5)
bound.apply_defaults()
print(bound.arguments)
