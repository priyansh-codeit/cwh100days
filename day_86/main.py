"""Day 86 · Walrus operator

An assignment expression stores a result and tests it in the same condition.

Try it: Insert an empty line and see whether the loop reaches the next topic.
"""

from io import StringIO

notes = StringIO("loops\nclasses\nfiles\n")
while line := notes.readline():
    print(line.strip())
