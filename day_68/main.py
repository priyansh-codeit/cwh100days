"""Day 68 · Exercise 7 · Clear the clutter

Select files by extension before generating sequential names. Preview changes first.

Try it: Use enumerate to produce 1.png and 2.png.
"""

from pathlib import Path

files = ["tree.png", "notes.txt", "river.PNG"]
for name in files:
    if Path(name).suffix.lower() == ".png":
        print(name)
