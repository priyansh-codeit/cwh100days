"""Day 86 · Reuse a match

A match object is useful both as a condition and as a source of
captured values.

Watch out: Assigning the result of a comparison instead of the match
leaves a boolean.

Try it: Add a line with no digits.
"""

import re

for line in ["Day 3", "skip", "Day 10"]:
    if match := re.fullmatch(r"Day (\d+)", line):
        print(int(match[1]))
