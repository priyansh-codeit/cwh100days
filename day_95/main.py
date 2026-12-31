"""Day 95 · Regular expressions

A raw string keeps backslashes intact. A capture group extracts just the digits following Day.

Try it: Change the pattern to match lowercase day as well.
"""

import re

text = "Day 2, Day 15, day 31 and 100 exercises"
print(re.findall(r"Day (\d+)", text))
