"""Day 70 · Construct from JSON

A class method turns a serialized object into a typed instance.
Calling cls preserves subclasses.

Watch out: Returning a fixed base type discards the subclass.

Try it: Handle an input that lacks minutes.
"""

import json
from dataclasses import dataclass


@dataclass
class Session:
    minutes: int

    @classmethod
    def load(cls, text):
        return cls(int(json.loads(text)["minutes"]))


class Review(Session):
    pass


print(Review.load('{"minutes":"20"}'))
