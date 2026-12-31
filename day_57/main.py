"""Day 57 · Classes and objects

A class defines behavior. Each instance can hold its own data, accessed through self.

Try it: Create a second lesson with a different topic.
"""


class Lesson:
    def show(self):
        print(self.topic)


lesson = Lesson()
lesson.topic = "Classes"
lesson.show()
