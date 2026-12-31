"""Day 87 · Archive a directory

The archive base name and source folder have separate roles. Read the
member list before sharing.

Watch out: Putting the archive inside the source directory can include
unintended files.

Try it: Add a second file and inspect the member list.
"""

import shutil, tempfile, zipfile
from pathlib import Path

with tempfile.TemporaryDirectory() as temp:
    folder = Path(temp) / "notes"
    folder.mkdir()
    (folder / "topic.txt").write_text("loops", encoding="utf-8")
    archive = shutil.make_archive(str(Path(temp) / "backup"), "zip", folder)
    with zipfile.ZipFile(archive) as z:
        print(z.namelist())
