"""Day 49 · Appending a journal

Append mode keeps earlier entries. Reopening the file demonstrates
persistence.

Watch out: Opening in write mode on every iteration truncates older
entries.

Try it: Compare append mode with write mode in this temporary folder.
"""

from tempfile import TemporaryDirectory
from pathlib import Path

with TemporaryDirectory() as folder:
    path = Path(folder) / "log.txt"
    for entry in ["loops", "files"]:
        with path.open("a", encoding="utf-8") as out:
            print(entry, file=out)
    print(path.read_text(encoding="utf-8"))
