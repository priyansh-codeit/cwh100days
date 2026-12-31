"""Day 62 · Access conventions

One leading underscore marks internal use. Two trigger name mangling, which does not enforce privacy.

Try it: Inspect vars on the object to see the stored names.
"""


class Notebook:
    def __init__(self):
        self.title = "Python"
        self._draft = True
        self.__pages = 12

    def page_count(self):
        return self.__pages


book = Notebook()
print(book.title, book.page_count())
