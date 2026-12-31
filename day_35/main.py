"""Day 35 · For with else

The else clause runs when the loop finishes without hitting break.

Try it: Choose a target that is present and compare the result.
"""

target = 7
for value in (1, 3, 5):
    if value == target:
        print("Found")
        break
else:
    print("Missing")
