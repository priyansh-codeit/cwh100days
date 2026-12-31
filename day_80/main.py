"""Day 80 · Multilevel inheritance

A method can pass through several generations of subclasses.

Try it: Check isinstance on each ancestor.
"""


class Device:
    def start(self):
        print("Ready")


class Computer(Device):
    pass


class Laptop(Computer):
    pass


laptop = Laptop()
laptop.start()
print(isinstance(laptop, Device))
