"""Day 77 · Combining durations

Return a new value when adding two durations. NotImplemented gives
Python a chance to try the other operand.

Watch out: Mutating the left operand makes an ordinary addition
unexpectedly change it.

Try it: Test the original values after adding.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Duration:
    minutes: int

    def __add__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return Duration(self.minutes + other.minutes)


a = Duration(15)
print(a + Duration(25), a)
