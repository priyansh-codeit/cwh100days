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
    8: "Result: 3",
    10: "900",
    27: "Correct!",
    30: "120",
    39: "₹200",
    47: "I ma",
    53: "56",
    63: "Computer:",
    67: "Python · on loan",
    75: "['1.png', '2.png', 'notes.txt']",
    82: "[300.0, 500.0]",
    93: "Python club opens",
    99: "3/3",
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
    if result.returncode or EXPECTED.get(day, "") not in result.stdout:
        raise RuntimeError(f"Day {day} failed\n{result.stdout}\n{result.stderr}")


if __name__ == "__main__":
    for day in range(1, 101):
        check(day)
    print("All 100 offline examples passed.")
