"""Day 66 · Shared state

Class attributes suit shared constants. Per-student lists belong on
instances.

Watch out: Appending to a class list changes what every student sees.

Try it: Predict the effect of moving topics outside the constructor.
"""


class Student:
    course = "Python"

    def __init__(self):
        self.topics = []


a, b = Student(), Student()
a.topics.append("sets")
print(b.course, a.topics, b.topics)
