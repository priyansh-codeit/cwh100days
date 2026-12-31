"""Day 80 · Extending a calculation

Each level delegates the existing score and contributes one rule.

Watch out: Skipping super loses bonuses accumulated earlier in the
chain.

Try it: Predict the result when the base score is 98.
"""


class Score:
    def points(self, n):
        return n


class Bonus(Score):
    def points(self, n):
        return super().points(n) + 5


class Capped(Bonus):
    def points(self, n):
        return min(100, super().points(n))


print(Capped().points(80), Capped().points(98))
