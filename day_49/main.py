"""Day 49 · File input and output

A with block closes the file automatically. A temporary folder keeps this exercise repeatable.

Try it: Append a second line before reading.
"""

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"
    with path.open("w", encoding="utf-8") as file:
        file.write("Learning Python\n")
    print(path.read_text(encoding="utf-8"))
