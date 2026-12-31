"""Day 46 · The os module

os.path joins path components with the correct separator for the operating system.

Try it: Print the name of the parent directory.
"""

import os

folder = os.path.dirname(os.path.abspath(__file__))
print(os.path.join(folder, "main.py"))
print(os.listdir(folder))
