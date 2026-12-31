"""Day 73 · Special methods

Python calls __str__ for readable text and __len__ for len.

Try it: Define __repr__ for a debugging view.
"""


class Shelf:
    def __init__(self, books):
        self.books = books

    def __len__(self):
        return len(self.books)

    def __str__(self):
        return ", ".join(self.books)


shelf = Shelf(["Python", "Java"])
print(shelf, len(shelf))
