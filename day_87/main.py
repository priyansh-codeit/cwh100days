"""Day 87 · Copying with shutil

copy2 copies a file and attempts to preserve metadata. Both paths here are temporary.

Try it: Edit the original and check whether the copy changes.
"""

from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

with TemporaryDirectory() as temp:
    source = Path(temp) / "lesson.txt"
    source.write_text("Day 87", encoding="utf-8")
    backup = Path(temp) / "backup.txt"
    shutil.copy2(source, backup)
    print(backup.read_text(encoding="utf-8"))
