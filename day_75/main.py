"""Day 75 · File organizer solution

Sort files for predictable numbering. Check destinations first to avoid overwriting existing files.

Try it: Add a text file and verify that it keeps its original name.
"""

from pathlib import Path
from tempfile import TemporaryDirectory


def organize(folder):
    images = sorted(
        p for p in folder.iterdir() if p.is_file() and p.suffix.lower() == ".png"
    )
    plan = [(src, folder / f"{i}.png") for i, src in enumerate(images, 1)]
    if any(dst.exists() for src, dst in plan):
        raise FileExistsError("A numbered file already exists")
    for src, dst in plan:
        print(src.name, "->", dst.name)
        src.rename(dst)


with TemporaryDirectory() as temp:
    folder = Path(temp)
    for name in ("tree.png", "notes.txt", "river.PNG"):
        (folder / name).touch()
    organize(folder)
    print(sorted(p.name for p in folder.iterdir()))
