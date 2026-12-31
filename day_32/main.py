"""Day 32 · Set methods

Intersection finds shared items. Difference finds those present only on one side.

Try it: Use union to list all topics.
"""

studied = {"loops", "lists"}
tested = {"loops", "sets"}
print(studied.intersection(tested))
print(studied.difference(tested))
