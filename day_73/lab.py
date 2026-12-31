"""Day 73 · Container protocol

Implementing iteration and membership makes a custom object work with
list and in.

Watch out: Returning a list directly from __iter__ fails because it
must return an iterator.

Try it: Add __len__ and test an empty object.
"""


class Topics:
    def __init__(self, *items):
        self.items = items

    def __iter__(self):
        return iter(self.items)

    def __contains__(self, name):
        return name.casefold() in [s.casefold() for s in self]


topics = Topics("Python", "Java")
print(list(topics), "python" in topics)
