"""Day 95 · Named captures

fullmatch validates a whole record. Named groups make extracted values
readable.

Watch out: A search can accept a valid fragment inside a malformed
line.

Try it: Reject values above Day 100 after converting the digits.
"""

import re

pattern = re.compile(r"Day (?P<day>\d+) - (?P<title>.+)")
for line in ["Day 91 - Generators", "skip Day 1 - Basics"]:
    match = pattern.fullmatch(line)
    print(match.groupdict() if match else "Rejected")
