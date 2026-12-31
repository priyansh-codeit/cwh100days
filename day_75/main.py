"""Day 75 · File organizer solution

Sort files for predictable numbering. Check destinations first to avoid overwriting existing files.

Try it: Add a text file and verify that it keeps its original name.
"""

from pathlib import Path
from tempfile import TemporaryDirectory


def plan(folder, extension="png"):
    if not extension.isalnum():
        raise ValueError("Use a simple extension such as png")
    files = sorted(
        p
        for p in folder.iterdir()
        if p.is_file()
        and not p.is_symlink()
        and p.suffix.lower() == "." + extension.lower()
    )
    changes = []
    for i, src in enumerate(files, 1):
        dest = folder / f"{i}.{extension.lower()}"
        if src == dest:
            continue
        if dest.exists() or dest.is_symlink():
            raise FileExistsError(f"Conflict: {dest}")
        changes.append((src, dest))
    return changes


def apply(changes):
    for src, dest in changes:
        # Creating a hard link fails if the target appeared after the preview.
        dest.hardlink_to(src)
        src.unlink()


def run(folder, extension, demo=False):
    changes = plan(folder, extension)
    for src, dest in changes:
        print(src.name, "->", dest.name)
    if not changes:
        print("Nothing to rename")
    elif demo or input("Type RENAME to apply: ") == "RENAME":
        apply(changes)
        print("Renamed", len(changes), "files")
    else:
        print("Cancelled")


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["--demo"]:
        with TemporaryDirectory() as temp:
            folder = Path(temp)
            for name in ("tree.png", "notes.txt", "river.PNG"):
                (folder / name).touch()
            run(folder, "png", True)
            print(sorted(p.name for p in folder.iterdir()))
    else:
        try:
            path = input("Folder: ").strip()
            if not path:
                raise ValueError("Enter a folder")
            run(Path(path).expanduser(), input("Extension [png]: ").strip() or "png")
        except (OSError, ValueError) as error:
            print("Stopped:", error)
