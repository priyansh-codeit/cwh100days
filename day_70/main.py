"""Day 70 · Alternative constructors

A class method can parse text and return a new instance by calling cls.

Try it: Parse a title that includes a second comma.
"""


class Lesson:
    def __init__(self, day, title):
        self.day = day
        self.title = title

    @classmethod
    def from_line(cls, line):
        number, title = line.split(",", 1)
        return cls(int(number), title.strip())


lesson = Lesson.from_line("70, Alternative constructors")
print(lesson.day, lesson.title)
