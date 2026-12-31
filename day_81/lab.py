"""Day 81 · Diamond lookup

Two sibling classes extend a shared base. The combined class visits
the base once through super.

Watch out: Calling both parent methods manually can execute the shared
base twice.

Try it: Reverse the base order and trace the result.
"""


class Base:
    def steps(self):
        return ["save"]


class Clean(Base):
    def steps(self):
        return ["clean"] + super().steps()


class Check(Base):
    def steps(self):
        return ["check"] + super().steps()


class Pipeline(Clean, Check):
    pass


print(Pipeline().steps())
