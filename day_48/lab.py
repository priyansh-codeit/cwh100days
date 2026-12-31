"""Day 48 · Enclosing scope

A closure keeps its own running total between calls. Each factory call
creates a new total.

Watch out: Without nonlocal the assignment makes count local to add.

Try it: Create two counters and interleave their calls.
"""


def counter():
    count = 0

    def add():
        nonlocal count
        count += 1
        return count

    return add


left, right = counter(), counter()
print(left(), left(), right())
