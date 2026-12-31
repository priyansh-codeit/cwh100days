"""Day 29 · Docstrings

A string at the start of a function becomes its built-in documentation.

Try it: Call help on the function to see its signature.
"""


def square(n):
    """Return the product of n and itself."""
    return n * n


print(square.__doc__)
print(square(6))
