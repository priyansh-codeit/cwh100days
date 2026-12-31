"""Day 38 · Custom errors

A named exception tells callers which rule was broken.

Try it: Change the value to 100 and check the boundary.
"""


class InvalidDay(ValueError):
    pass


def check_day(day):
    if not 1 <= day <= 100:
        raise InvalidDay("Choose a day from 1 to 100")
    return day


try:
    print(check_day(101))
except InvalidDay as error:
    print(error)
