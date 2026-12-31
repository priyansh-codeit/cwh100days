"""Day 88 · Shout-out solution

Separate the message from the speech engine so the same text can be previewed offline.

Try it: Install pyttsx3 and pass --speak to hear the names on a supported computer.
"""

import argparse


def messages(names):
    for name in names:
        if name.strip():
            yield f"Shout-out to {name.strip()}!"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--speak", action="store_true")
    parser.add_argument("names", nargs="*")
    args = parser.parse_args()
    names = args.names or input("Names separated by commas: ").split(",")
    lines = list(messages(names))
    if not lines:
        parser.error("Enter at least one name")
    print(*lines, sep="\n")
    if args.speak:
        try:
            import pyttsx3

            engine = pyttsx3.init()
            for line in lines:
                engine.say(line)
            engine.runAndWait()
        except (ImportError, RuntimeError, OSError) as error:
            parser.error(f"Speech unavailable: {error}")


if __name__ == "__main__":
    main()
