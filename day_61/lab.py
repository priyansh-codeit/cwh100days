"""Day 61 · Reuse base behavior

A child specializes the output while delegating common formatting to
the parent.

Watch out: Copying the parent implementation leaves two places to fix.

Try it: Add another subclass for a warning.
"""


class Message:
    def render(self, text):
        return text.strip()


class Notice(Message):
    def render(self, text):
        return "Notice: " + super().render(text)


print(Notice().render("  Revision due "))
