"""Day 45 · Import behavior

Run the same file under a module name and as a script. Only the latter
enters the guard.

Watch out: An unguarded prompt blocks every importer.

Try it: Add a print above the guard and count how often it runs.
"""

from pathlib import Path
import runpy

path = str(Path(__file__).with_name("main.py"))
module = runpy.run_path(path, run_name="lesson")
print("Imported", module["greet"].__name__)
runpy.run_path(path, run_name="__main__")
