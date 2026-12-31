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
    if len(word) < 9:
        raise ValueError("A padded word needs at least nine characters")
    core = word[3:-3]
    return core[-1] + core[:-1]


def transform(message, operation):
    import re

    return re.sub(r"\S+", lambda match: operation(match.group()), message)


if __name__ == "__main__":
    while True:
        mode = input("Encode, decode or quit (e/d/q): ").strip().lower()
        if mode == "q":
            break
        if mode not in ("e", "d"):
            continue
        try:
            print(transform(input("Message: "), encode if mode == "e" else decode))
        except ValueError as error:
            print(error)
