"""Day 06 · Variables and types

A name refers to a value. The value has a type that determines what operations work.

Try it: Compare 5 + 5 with "5" + "5".
"""

topic = "Python"
day = 6
finished = False
for value in (topic, day, finished, 2.5):
    print(value, type(value).__name__)
