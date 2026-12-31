"""Day 65 · Static methods

A static method groups a utility with a class without requiring an instance or class argument.

Try it: Handle an empty title.
"""


class Book:
    @staticmethod
    def clean_title(title):
        return title.strip().title()


print(Book.clean_title("  python basics "))
