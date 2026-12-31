"""Day 79 · Combining mixins

Small mixins add independent export methods to a single record.

Watch out: Overlapping method names make the base order significant.

Try it: Add a third method for uppercase text.
"""

import json


class AsJson:
    def json(self):
        return json.dumps(vars(self))


class AsText:
    def text(self):
        return self.title


class Lesson(AsJson, AsText):
    def __init__(self, title):
        self.title = title


lesson = Lesson("Python")
print(lesson.text(), lesson.json())
