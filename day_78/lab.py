"""Day 78 · Specializing a report

A summary is a report with a shorter rendering rule. Existing callers
can use either type.

Watch out: An unrelated class should hold a report as a field instead
of inheriting it.

Try it: Handle a report with no lines.
"""


class Report:
    def render(self, lines):
        return "\n".join(lines)


class Summary(Report):
    def render(self, lines):
        return super().render(lines[:1])


print(Summary().render(["Title", "Details"]))
