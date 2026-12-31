"""Day 92 · Bounded caches

A least-recently-used cache evicts older keys. The sequence below
promotes a before c displaces b.

Watch out: Caching a changing external value can serve stale data.

Try it: Compare hits for cache sizes one and three.
"""

from functools import lru_cache


@lru_cache(maxsize=2)
def label(key):
    return key.upper()


for key in "abacb":
    print(label(key))
print(label.cache_info())
