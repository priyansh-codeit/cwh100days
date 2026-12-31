"""Day 37 · Finally

A finally block runs even when a function returns early.

Try it: Try a valid number and watch the order of the messages.
"""


def parse(text):
    try:
        return int(text)
    except ValueError:
        return None
    finally:
        print("Attempt finished")


print(parse("abc"))
