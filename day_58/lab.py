"""Day 58 · Constructor defaults

Create a fresh list for each notebook when no entries are provided.

Watch out: A list used directly as a default is shared across calls.

Try it: Pass an existing list and verify that editing the notebook
leaves it unchanged.
"""


class Notebook:
    def __init__(self, entries=None):
        self.entries = [] if entries is None else list(entries)


a, b = Notebook(), Notebook()
a.entries.append("classes")
print(a.entries, b.entries)
