"""Day 69 · Class methods

A class method receives the class as cls and can update shared settings.

Try it: Create two readers before changing the limit.
"""


class Reader:
    limit = 3

    @classmethod
    def set_limit(cls, value):
        cls.limit = value


Reader.set_limit(5)
print(Reader().limit)
