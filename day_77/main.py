"""Day 77 · Operator overloading

Defining __add__ tells Python what + means for two vectors.

Try it: Implement subtraction with __sub__.
"""

from dataclasses import dataclass


@dataclass
class Vector:
    x: int
    y: int

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)


print(Vector(1, 2) + Vector(3, 4))
