"""Day 74 · Method overriding

A child class can provide its own version of an inherited method.

Try it: Use a width of 5 and compare both areas.
"""


class Shape:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        raise NotImplementedError


class Rectangle(Shape):
    def area(self):
        return self.width * self.height


class Triangle(Shape):
    def area(self):
        return self.width * self.height / 2


for shape in (Rectangle(4, 3), Triangle(4, 3)):
    print(shape.area())
