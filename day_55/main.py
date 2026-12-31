"""Day 55 · Exercise 5 · Snake, Water, Gun

There are nine possible pairs of moves. Equal moves draw, and each move beats one other move.

Try it: Add the three winning pairs and handle losses.
"""

import random

moves = ["snake", "water", "gun"]
player = "snake"
computer = random.choice(moves)
print(player, computer)
print("Draw" if player == computer else "Decide the winner")
