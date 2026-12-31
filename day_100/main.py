"""Day 100 · Review and next steps

Use the journal itself as a small project. Count available lessons separately from personal progress.

Try it: Read your reflections and pick one project to rebuild without the solution.
"""

from pathlib import Path

root = Path(__file__).resolve().parent.parent
available = [day for day in range(1, 101) if any((root / f"day_{day}").glob("*.py"))]
print(f"Lessons with Python files: {len(available)}/100")
print("Which concept can I now explain with an example?")
print("Where did I get stuck, and what fixed it?")
print("Which project would I build next?")
