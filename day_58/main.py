"""Day 58 · Constructors

Python calls __init__ to set up each new instance with its own starting values.

Try it: Create another instance and compare its attributes.
"""


class Lesson:
    def __init__(self, day, topic):
        self.day = day
        self.topic = topic


lesson = Lesson(58, "Constructors")
print(lesson.day, lesson.topic)
