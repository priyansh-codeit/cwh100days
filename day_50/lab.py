"""Day 50 · Stream a CSV

DictReader uses the first row for keys. Iterating processes a row at a
time.

Watch out: Splitting on commas breaks quoted fields containing a
comma.

Try it: Compute the total minutes.
"""

import csv, io

records = io.StringIO('topic,minutes\n"lists, tuples",20\nsets,15\n')
for row in csv.DictReader(records):
    print(row["topic"], int(row["minutes"]))
