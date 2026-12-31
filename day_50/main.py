"""Day 50 · Reading lines

readline consumes one line. readlines returns the remaining lines as a list.

Try it: Read twice before calling readlines.
"""

from io import StringIO

with StringIO("first\nsecond\nthird\n") as file:
    print(file.readline().strip())
    print(file.readlines())
