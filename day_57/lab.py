"""Day 57 · Object collaboration

One object can delegate a calculation to another instead of
duplicating its logic.

Watch out: Storing only a copied price makes later changes invisible.

Try it: Change the book price after creating the order.
"""


class Book:
    price = 120


class Order:
    def total(self, book, count):
        return book.price * count


order = Order()
book = Book()
print(order.total(book, 3))
