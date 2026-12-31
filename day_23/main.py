"""Day 23 · List methods

append adds an item. sort changes the list in place and pop removes and returns an item.

Try it: Sort in reverse order and observe which item pop removes.
"""

scores = [8, 3, 5]
scores.append(7)
scores.sort()
print("Highest:", scores.pop())
print("Remaining:", scores)
