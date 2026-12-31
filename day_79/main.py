"""Day 79 · Multiple inheritance

A class can inherit behaviors from two parents. The method resolution order determines lookup priority.

Try it: Give both parents a status method and switch their order.
"""


class Printer:
    def print_page(self):
        print("Printing")


class Scanner:
    def scan(self):
        print("Scanning")


class Copier(Printer, Scanner):
    pass


device = Copier()
device.scan()
device.print_page()
print(Copier.__mro__)
