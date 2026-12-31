"""Day 46 · Environment settings

An environment variable can override a default without editing code.

Watch out: Environment values arrive as strings even when they look
numeric.

Try it: Set STUDY_MINUTES to 45 and compare the output.
"""

import os

raw = os.getenv("STUDY_MINUTES", "25")
try:
    print(int(raw) * 60, "seconds")
except ValueError:
    print("Use a whole number")
