"""Day 60 · Getters and setters

A property can validate an assignment while keeping normal attribute syntax.

Try it: Assign a negative value to trigger the check.
"""


class Score:
    def __init__(self, value):
        self.value = value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new):
        if not 0 <= new <= 100:
            raise ValueError("Expected 0 to 100")
        self._value = new


score = Score(70)
score.value = 85
print(score.value)
