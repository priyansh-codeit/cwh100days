"""Day 53 · Lazy pipelines

Mapping produces an iterator. A reduction consumes it so a second pass
has no values left.

Watch out: Counting the iterator first can empty it before processing.

Try it: Use a list when both passes need values.
"""

from functools import reduce
from operator import mul

values = map(int, filter(str.isdecimal, ["2", "x", "3"]))
print(reduce(mul, values, 1), list(values))
