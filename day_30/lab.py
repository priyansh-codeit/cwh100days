"""Day 30 · Recursive search

Each call removes one level of nesting. A number is already a complete
answer.

Watch out: Calling the function with the same list forever eventually
hits the recursion limit.

Try it: What does an empty list contribute?
"""


def total(value):
    if isinstance(value, int):
        return value
    return sum(total(child) for child in value)


print(total([2, [3, [4]], []]))
