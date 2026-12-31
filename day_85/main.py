"""Day 85 · Command-line utilities

argparse turns command-line text into named arguments and generates help.

Try it: Run this script with --minutes 45 and then with --help.
"""

import argparse

parser = argparse.ArgumentParser(description="Convert study minutes to seconds")
parser.add_argument("--minutes", type=int, default=25)
args = parser.parse_args()
print(args.minutes * 60, "seconds")
