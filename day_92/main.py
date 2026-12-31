"""Day 92 · Function caching

A cache reuses earlier results for the same arguments. Hits count calls that avoided recalculation.

Try it: Call cache_clear before the second call and compare statistics.
"""

from functools import cache


@cache
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


for _ in range(2):
    print(fibonacci(20), fibonacci.cache_info())
