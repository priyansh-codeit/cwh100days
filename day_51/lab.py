"""Day 51 · Random access

A negative offset relative to the end finds the last record without
reading the whole file.

Watch out: Text streams have restrictions on relative seeks. Use bytes
for byte offsets.

Try it: Read the first three bytes again.
"""

from io import BytesIO, SEEK_END

data = BytesIO(b"ABCDEF")
data.seek(-3, SEEK_END)
print(data.tell(), data.read())
