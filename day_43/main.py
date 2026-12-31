"""Day 43 · Virtual environments

A virtual environment keeps project packages separate. The interpreter path shows which Python is running.

Try it: Run python -m venv .venv and run this file with the new interpreter.
"""

import sys

print("Interpreter:", sys.executable)
print("Inside a virtual environment:", sys.prefix != sys.base_prefix)
