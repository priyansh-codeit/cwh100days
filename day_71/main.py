"""Day 71 · Inspecting objects

dir lists attribute names. An instance dictionary shows stored attributes and help displays documentation.

Try it: Compare dir on a string and a list.
"""


class Lesson:
    """A topic from the learning journal."""

    def __init__(self, title):
        self.title = title


lesson = Lesson("Introspection")
print([name for name in dir(lesson) if not name.startswith("_")])
print(lesson.__dict__)
help(Lesson)
