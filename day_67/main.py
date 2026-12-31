"""Day 67 · Library solution

Deriving the count from the catalog keeps it accurate after books are added or removed.

Try it: Borrow a book, try to remove it, then return it and retry.
"""


class Library:
    def __init__(self):
        self.books = {}

    @property
    def count(self):
        return len(self.books)

    def update(self, action, title):
        title = title.strip()
        if not title:
            raise ValueError("Enter a title")
        key = title.casefold()
        if action == "add":
            if key in self.books:
                raise ValueError("Already catalogued")
            self.books[key] = (title, False)
            return
        if key not in self.books:
            raise ValueError("Unknown book")
        original, on_loan = self.books[key]
        if action == "remove":
            if on_loan:
                raise ValueError("Return the book first")
            del self.books[key]
        elif action in ("borrow", "return"):
            if on_loan == (action == "borrow"):
                raise ValueError("Status already set")
            self.books[key] = (original, not on_loan)
        else:
            raise ValueError("Unknown action")

    def search(self, term=""):
        for key, (title, on_loan) in sorted(self.books.items()):
            if term.casefold() in key:
                yield f"{title} · {'on loan' if on_loan else 'available'}"


if __name__ == "__main__":
    library = Library()
    print(
        "Session library · add, borrow, return, remove or find followed by a title. List or q."
    )
    while True:
        action, _, title = input("> ").strip().partition(" ")
        action = action.lower()
        if action == "q":
            break
        if action in ("find", "list"):
            print(*library.search(title), sep="\n")
            print("Total books:", library.count)
        else:
            try:
                library.update(action, title)
            except ValueError as error:
                print(error)
