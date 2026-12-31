"""Day 74 · Polymorphic pricing

The same total method can apply different discount policies without
checking object types.

Watch out: Changing the argument list in a subclass can break callers.

Try it: Add a capped discount and test all policies in a loop.
"""


class Price:
    def total(self, amount):
        return amount


class StudentPrice(Price):
    def total(self, amount):
        return amount * 0.8


for policy in [Price(), StudentPrice()]:
    print(policy.total(100))
