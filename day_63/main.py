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


player = input("Snake, water or gun? ").strip().lower()
if player in beats:
    computer = random.choice(list(beats))
    print("Computer:", computer)
    print(result(player, computer))
else:
    print("Unknown move")
