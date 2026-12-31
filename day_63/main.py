"""Day 63 · Snake, Water, Gun solution

A dictionary maps each move to the move it beats. Check draws before comparing the winner.

Try it: Print all nine outcomes with nested loops.
"""

import random

beats = {"snake": "water", "water": "gun", "gun": "snake"}


def result(player, computer):
    if player == computer:
        return "Draw"
    return "Win" if beats[player] == computer else "Loss"


if __name__ == "__main__":
    scores = {"Win": 0, "Draw": 0, "Loss": 0}
    while True:
        player = input("Snake, water, gun or q: ").strip().lower()
        if player == "q":
            break
        if player not in beats:
            print("Unknown move")
            continue
        computer = random.choice(list(beats))
        outcome = result(player, computer)
        scores[outcome] += 1
        print("Computer:", computer, outcome)
    print("Final score:", scores)
