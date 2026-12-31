"""Day 59 · Decorators

A decorator wraps a function to add behavior while preserving its result.

Try it: Print a second message after the wrapped call.
"""

from functools import wraps


def trace(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("Calling", function.__name__)
        return function(*args, **kwargs)

    return wrapper


@trace
def square(n):
    return n * n


print(square(4))
