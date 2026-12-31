"""Day 52 · Tie-breaking keys

Python compares tuple elements left to right. Negating the score puts
higher scores first.

Watch out: Using reverse on the entire tuple reverses alphabetical
order too.

Try it: Add a third equal score and predict its position.
"""

rows = [("Zoya", 9), ("Dev", 7), ("Asha", 9)]
print(sorted(rows, key=lambda row: (-row[1], row[0])))
