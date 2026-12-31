"""Day 88 · Shout-out solution

Separate the message from the speech engine so the same text can be previewed offline.

Try it: Install pyttsx3 and pass --speak to hear the names on a supported computer.
"""

import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--speak", action="store_true")
args = parser.parse_args()
if args.speak:
    import pyttsx3

    engine = pyttsx3.init()

for name in ("Priyansh", "Asha"):
    message = f"Shout-out to {name}!"
    print(message)
    if args.speak:
        engine.say(message)
if args.speak:
    engine.runAndWait()
