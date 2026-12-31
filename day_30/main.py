"""Day 30 · Recursion

Each call solves a smaller problem. A base case stops the chain.

Try it: Trace the calls for factorial(3) on paper.
"""


def factorial(n):
    if n < 0:
        raise ValueError("Expected a nonnegative integer")
    if n == 0:
        return 1
    return n * factorial(n - 1)


print(factorial(5))
