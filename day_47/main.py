"""Day 47 · Word puzzle solution

Undo the padding before moving the last character back to the front. This is a word game only.

Try it: Test one-letter, two-letter and three-letter words.
"""

import random
import string


def padding():
    return "".join(random.choices(string.ascii_lowercase, k=3))


def encode(word):
    if len(word) < 3:
        return word[::-1]
    return padding() + word[1:] + word[0] + padding()


def decode(word):
    if len(word) < 3:
        return word[::-1]
    core = word[3:-3]
    return core[-1] + core[:-1]


words = "I am new to Python".split()
coded = [encode(word) for word in words]
print(" ".join(coded))
restored = [decode(word) for word in coded]
assert restored == words
print(" ".join(restored))
