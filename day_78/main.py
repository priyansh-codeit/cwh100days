"""Day 78 · Single inheritance

One direct parent supplies shared behavior to its child.

Try it: Override the inherited method in the child.
"""


class Device:
    def power_on(self):
        print("Power on")


class Laptop(Device):
    def type_text(self):
        print("Hello")


machine = Laptop()
machine.power_on()
machine.type_text()
