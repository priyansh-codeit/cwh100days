"""Day 65 · Validation helpers

A static method checks syntax independently of any one instance.

Watch out: A static method receives no automatic self or cls argument.

Try it: Reject titles longer than 30 characters.
"""


class Lesson:
    @staticmethod
    def valid(title):
        return bool(title.strip())

    def __init__(self, title):
        if not self.valid(title):
            raise ValueError("Empty title")
        self.title = title.strip()


print(Lesson.valid(" "), Lesson(" Loops ").title)
