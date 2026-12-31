"""Day 52 · Lambda functions

A lambda is a short function. A sorting key selects which part to compare.

Try it: Sort by name instead of score.
"""

results = [("Ria", 7), ("Aman", 9)]
print(sorted(results, key=lambda row: row[1]))
