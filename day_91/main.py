"""Day 91 · Generators

yield gives back one result at a time. The next request resumes the function where it paused.

Try it: Call next twice before consuming the remaining values.
"""


def squares(limit):
    for n in range(limit):
        yield n * n


values = squares(5)
print(next(values))
print(list(values))
