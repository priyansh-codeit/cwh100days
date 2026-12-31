"""Day 53 · Map, filter and reduce

filter selects values, map transforms them and reduce combines them into one result.

Try it: Find the sum of squares of the odd numbers instead.
"""

from functools import reduce
from operator import add

even = filter(lambda n: n % 2 == 0, range(1, 7))
squares = map(lambda n: n * n, even)
print(reduce(add, squares, 0))
