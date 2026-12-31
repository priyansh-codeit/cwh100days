"""Day 38 · Domain errors

A specific exception lets callers handle an invalid balance separately
from parsing errors.

Watch out: Changing state before validation can leave an invalid
balance.

Try it: Check a withdrawal equal to the balance.
"""


class InsufficientFunds(ValueError):
    pass


def withdraw(balance, amount):
    if amount < 0:
        raise ValueError("Negative withdrawal")
    if amount > balance:
        raise InsufficientFunds("Over budget")
    return balance - amount


try:
    print(withdraw(50, 70))
except InsufficientFunds as error:
    print(error)
