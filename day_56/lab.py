"""Day 56 · Model a study session

A session groups a timer with the operation that updates it. Two
sessions own separate totals.

Watch out: A single global timer mixes unrelated sessions.

Try it: Add a reset method to one session.
"""


class Session:
    def __init__(self):
        self.minutes = 0

    def study(self, minutes):
        if minutes <= 0:
            raise ValueError("Use positive minutes")
        self.minutes += minutes


a, b = Session(), Session()
a.study(20)
a.study(5)
print(a.minutes, b.minutes)
