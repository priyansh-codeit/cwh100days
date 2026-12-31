"""Day 39 · Quiz solution

A loop reuses the same scoring rules for every question. A wrong answer ends the round.

Try it: Add a third question and double its prize.
"""

questions = [
    ("Which type holds text?", ["int", "str", "bool"], 2),
    ("What is 2 ** 3?", ["6", "9", "8"], 3),
    ("Which type has unique elements?", ["list", "set", "tuple"], 2),
    ("What does range(3) end with?", ["2", "3", "4"], 1),
    ("Which keyword sends a value back?", ["print", "pass", "return"], 3),
]


def play():
    prize = 0
    for level, (prompt, choices, correct) in enumerate(questions, 1):
        print(f"Round {level} for ₹{100*2**(level-1)} · {prompt}")
        for i, choice in enumerate(choices, 1):
            print(i, choice)
        while True:
            answer = input("Choose 1–3 or q to leave: ").strip().lower()
            if answer == "q":
                return prize
            if answer in ("1", "2", "3"):
                break
            print("Invalid option")
        if int(answer) != correct:
            print("Correct answer:", choices[correct - 1])
            break
        prize = 100 * 2 ** (level - 1)
    return prize


if __name__ == "__main__":
    print(f"Prize: ₹{play()}")
