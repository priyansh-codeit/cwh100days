"""Day 51 · Seek and tell

tell reports the stream position. seek moves it before the next read.

Try it: Move to position 2 and read three characters.
"""

from io import StringIO

with StringIO("Python") as file:
    print(file.read(2), file.tell())
    file.seek(0)
    print(file.read())
