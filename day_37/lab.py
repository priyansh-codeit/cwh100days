"""Day 37 · Resource cleanup

A return still triggers finally. The caller sees the result only after
cleanup.

Watch out: A return inside finally can swallow a pending exception.

Try it: Raise an error in the try block and observe cleanup.
"""

from io import StringIO


def first(stream):
    try:
        return stream.readline().strip()
    finally:
        stream.close()


stream = StringIO("first\nsecond")
print(first(stream), stream.closed)
