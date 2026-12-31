"""Day 33 · Dictionaries

A dictionary maps unique keys to values. get can supply a fallback for a missing key.

Try it: Add a score for strings.
"""

scores = {"loops": 8, "lists": 9}
print(scores["loops"])
print(scores.get("strings", "Pending"))
