"""Day 25 · Tuple operations

Concatenation creates a new tuple and leaves the original intact.

Try it: Count how often 2 appears in the new tuple.
"""

original = (1, 2, 3)
extended = original + (2, 4)
print(original, extended, extended.index(2))
