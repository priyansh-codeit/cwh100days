"""Day 67 · Library solution

Deriving the count from the list keeps it accurate after books are added or removed.

Try it: Add a remove_book method and test the count.
"""


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title):
        self.books.append(title)

    @property
    def count(self):
        return len(self.books)

    def show(self):
        print(f"{self.count} books")
        for i, title in enumerate(self.books, 1):
            print(i, title)


library = Library()
library.add_book("Python Basics")
library.add_book("Data Structures")
library.show()
