"""Day 42 · Enumerate

enumerate pairs each item with a counter while iterating.

Try it: Change the start value to zero.
"""

for position, topic in enumerate(["loops", "lists", "sets"], start=1):
    print(position, topic)
