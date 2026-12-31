"""Day 54 · Identity and equality

Equality compares values. Identity checks whether two names refer to the same object.

Try it: Append a value through alias and compare all three lists.
"""

a = [1, 2]
b = a.copy()
alias = a
print(a == b, a is b, a is alias)
