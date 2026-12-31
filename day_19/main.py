"""Day 19 · Break and continue

continue skips one iteration. break ends the loop entirely.

Try it: Move the zero to the beginning and predict what prints.
"""

for number in [3, -1, 5, 0, 8]:
    if number == 0:
        break
    if number < 0:
        continue
    print(number)
