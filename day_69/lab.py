"""Day 69 · Subclass configuration

Assigning through cls lets a subclass override an inherited setting
without changing the parent.

Watch out: Hard-coding the parent name always changes the parent.

Try it: Set a separate limit for a second subclass.
"""


class Plan:
    days = 7

    @classmethod
    def configure(cls, days):
        cls.days = days


class Intensive(Plan):
    pass


Intensive.configure(3)
print(Plan.days, Intensive.days)
