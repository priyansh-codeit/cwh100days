"""Day 85 · Command validation

Parsing an explicit argument list tests the command without changing
the process arguments.

Watch out: Converting numbers with int alone accepts negative values
too.

Try it: Add a verbose flag and inspect the parsed namespace.
"""

import argparse


def parse(args):
    parser = argparse.ArgumentParser()
    parser.add_argument("day", type=int, choices=range(1, 101))
    parser.add_argument("--mode", choices=["read", "review"], default="read")
    return parser.parse_args(args)


print(parse(["12"]), parse(["12", "--mode", "review"]))
