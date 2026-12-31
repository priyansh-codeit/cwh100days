"""Day 81 · Hybrid inheritance

Two children of one parent form a hierarchy. Inheriting from both creates a diamond.

Try it: Count how many times Device occurs in the lookup order.
"""


class Device:
    pass


class Printer(Device):
    pass


class Scanner(Device):
    pass


class Copier(Printer, Scanner):
    pass


print([cls.__name__ for cls in Copier.mro()])
