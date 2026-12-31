"""Run one offline example per day with sample input."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
INPUTS = {
    2: "What is the time?",
    10: "15",
    27: "2",
    8: "19 % 4\nq",
    26: "Priyansh\n12:00",
    39: "2\n3\nq",
    47: "e\nI am\nq",
    63: "snake\nq",
    67: "add Python\nborrow Python\nlist\nq",
    88: "Priyansh",
}
EXPECTED = {
    1: "Hello World\n5",
    2: "The time is",
    3: "5.0",
    4: "161",
    5: "2026-12-31 Thursday",
    6: "False bool",
    7: "Sum: 23",
    8: "Result: 3",
    9: "125\n17",
    10: "900",
    11: "P\ny\nt\nh\no\nn",
    12: "21 yaD",
    13: "learn python",
    14: "Pass",
    15: "Good ",
    16: "Running",
    17: "5 35",
    18: "3\n2\n1\nGo!",
    19: "3\n5",
    20: "12",
    21: "Welcome, Priyansh!",
    22: "'functions', 'strings', 'lists'",
    23: "Remaining: [3, 5, 7]",
    24: "3 4",
    25: "(1, 2, 3, 2, 4)",
    26: "Good afternoon, Priyansh!",
    27: "Correct!",
    28: "₹37.50",
    29: "36",
    30: "120",
    31: "['lists', 'loops'] 2",
    32: "{'lists'}",
    33: "Pending",
    34: "'loops': 10",
    35: "Missing",
    36: "Cannot divide by zero\nNeed an integer",
    37: "Attempt finished\nNone",
    38: "Choose a day from 1 to 100",
    39: "Prize: ₹200",
    40: "ew\novel\nythonp",
    41: "pass",
    42: "3 sets",
    43: "Inside a virtual environment:",
    44: "9.0",
    45: "Hello from the script",
    46: "main.py",
    47: "I ma",
    48: "Local: 20\nGlobal: 10",
    49: "Learning Python",
    50: "second\\n",
    51: "Py 2\nPython",
    52: "('Ria', 7), ('Aman', 9)",
    53: "56",
    54: "True False True",
    55: "snake ",
    56: "'Python', 'Algorithms'",
    57: "Classes",
    58: "58 Constructors",
    59: "Calling square\n16",
    60: "85",
    61: "What is 5 ** 2?",
    62: "Python 12",
    63: "Computer:",
    64: "['Python Basics']",
    65: "Python Basics",
    66: "5 3 3",
    67: "Python · on loan",
    68: "tree.png\nriver.PNG",
    69: "5",
    70: "70 Alternative constructors",
    71: "'title': 'Introspection'",
    72: "Python https://www.python.org/",
    73: "Python, Java 2",
    74: "12\n6.0",
    75: "['1.png', '2.png', 'notes.txt']",
    76: "PDF bytes:",
    77: "Vector(x=4, y=6)",
    78: "Power on\nHello",
    79: "Scanning\nPrinting",
    80: "Ready\nTrue",
    81: "'Printer', 'Scanner', 'Device'",
    82: "[300.0, 500.0]",
    83: "Shout-out to Asha!",
    84: "Elapsed:",
    85: "1500 seconds",
    86: "loops\nclasses\nfiles",
    87: "Day 87",
    88: "Shout-out to Priyansh!",
    89: "https://pypi.org/pypi/requests/json",
    90: "College sports day",
    91: "[1, 4, 9, 16]",
    92: "6765 CacheInfo",
    93: "Python club opens",
    94: "Time for a glass of water",
    95: "['2', '15']",
    96: "['A', 'B']",
    97: "'Sample 1', 'Sample 2', 'Sample 3'",
    98: "[332833500, 2664667000, 8995500500]",
    99: "3/3 · Time for water!",
    100: "0/100 days practiced",
}


def check(day):
    name = {1: "hello.py", 2: "match.py"}.get(day, "main.py")
    script = ROOT / f"day_{day}" / name
    result = subprocess.run(
        [
            sys.executable,
            "-X",
            "utf8",
            str(script),
            *(
                ["--demo"]
                if day in (75, 82)
                else ["--db", ":memory:"] if day == 100 else []
            ),
        ],
        input=INPUTS.get(day, "") + "\n",
        capture_output=True,
        encoding="utf-8",
        timeout=15,
    )
    if result.returncode or EXPECTED[day] not in result.stdout:
        raise RuntimeError(f"Day {day} failed\n{result.stdout}\n{result.stderr}")


if __name__ == "__main__":
    for day in range(1, 101):
        check(day)
    labs = sorted(ROOT.glob("day_*/lab.py"))
    for lab in labs:
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(lab)],
            capture_output=True,
            encoding="utf-8",
            timeout=15,
        )
        if result.returncode or not result.stdout.strip():
            raise RuntimeError(f"{lab} failed\n{result.stderr}")
    print(f"All 100 offline examples and {len(labs)} labs passed.")
