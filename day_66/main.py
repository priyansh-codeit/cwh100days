"""Day 66 · Class and instance variables

Instances share a class attribute until one assigns its own value under the same name.

Try it: Change the class attribute and compare both instances.
"""


class Reader:
    limit = 3


first = Reader()
second = Reader()
first.limit = 5
print(first.limit, second.limit, Reader.limit)
