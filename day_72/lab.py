"""Day 72 · Cooperative calls

super follows the actual lookup order. Each participating class
contributes once.

Watch out: Calling a parent by name bypasses other classes in a
combined hierarchy.

Try it: Swap the two mixins and predict the label.
"""


class Base:
    def label(self):
        return "lesson"


class New(Base):
    def label(self):
        return "new " + super().label()


class Short(Base):
    def label(self):
        return "short " + super().label()


class Card(New, Short):
    pass


print(Card().label())
