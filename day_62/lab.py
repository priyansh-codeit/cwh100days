"""Day 62 · Protecting state

Expose a tuple snapshot of string entries so a caller cannot append
through the public view.

Watch out: Returning the internal list lets callers bypass validation.

Try it: Save a snapshot, add another entry and compare the two views.
"""


class Notes:
    def __init__(self):
        self._lines = []

    def add(self, text):
        if text.strip():
            self._lines.append(text.strip())

    @property
    def lines(self):
        return tuple(self._lines)


notes = Notes()
notes.add(" hello ")
notes.add(" ")
print(notes.lines)
