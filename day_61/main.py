"""Day 61 · Inheritance

A subclass can reuse a parent method and add its own behavior.

Try it: Add a second subclass for a recorded lesson.
"""


class Lesson:
    def start(self):
        print("Lesson started")


class Quiz(Lesson):
    def ask(self):
        print("What is 5 ** 2?")


quiz = Quiz()
quiz.start()
quiz.ask()
