"""Day 64 · Exercise 6 · Library

Each library needs its own list of books. Creating the list in __init__ prevents accidental sharing.

Try it: Add an add_book method and display the current count.
"""


class Library:
    def __init__(self):
        self.books = []


shelf = Library()
shelf.books.append("Python Basics")
print(shelf.books)
