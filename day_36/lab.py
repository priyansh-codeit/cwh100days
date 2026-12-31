"""Day 36 · Parsing rows

Keep the try block around the conversion so valid rows survive an
invalid one.

Watch out: Catching every exception can hide a typo in the
calculation.

Try it: Report the bad line number alongside the value.
"""

scores = []
for value in ["7", "absent", "9"]:
    try:
        scores.append(int(value))
    except ValueError:
        print("Skipped", value)
print(sum(scores) / len(scores))
