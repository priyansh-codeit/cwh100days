"""Day 54 · Nested copies

A shallow copy creates a new outer list and shares inner lists.

Watch out: Copying only the outer container leaves mutations visible
in both copies.

Try it: Print the identity of the first row in each copy.
"""

from copy import deepcopy

rows = [[1], [2]]
shallow = rows.copy()
deep = deepcopy(rows)
rows[0].append(3)
print(shallow, deep)
