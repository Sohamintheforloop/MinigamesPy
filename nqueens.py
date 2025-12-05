# -*- coding: utf-8 -*-
"""
Created on Thu Sep 18 12:19:20 2025

@author: Soham
"""

"""
Terminal-based N-Queens Game
- Supports board sizes: 2, 4, 8
- Player pieces = W (white queens)
- Bot reveals some fixed black queens (B) depending on difficulty
- Commands: show, place r c, check, hint, auto, reset, quit
"""
import random

# --- N-Queens solver ---
def solve_n_queens(n):
    solutions = []
    cols, diag1, diag2 = set(), set(), set()
    board = [-1] * n

    def backtrack(row=0):
        if row == n:
            solutions.append(board.copy())
            return
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            cols.add(col); diag1.add(row - col); diag2.add(row + col)
            board[row] = col
            backtrack(row + 1)
            cols.remove(col); diag1.remove(row - col); diag2.remove(row + col)
            board[row] = -1
    backtrack()
    return solutions

# --- Game class ---
class NQueensGame:
    def __init__(self, n=8, difficulty="Medium"):
        self.n = n
        self.difficulty = difficulty
        self.solutions = solve_n_queens(n)
        if not self.solutions:
            self.target_solution, self.fixed_black = None, []
            print(f"No solutions exist for N={n}.")
        else:
            self.target_solution = random.choice(self.solutions)
            self.fixed_black = self._init_black()
        self.player_queens = {}

    def _init_black(self):
        if self.difficulty == "Easy":
            reveal = max(1, self.n // 2)
        elif self.difficulty == "Medium":
            reveal = max(1, self.n // 3)
        else:
            reveal = 0
        rows = list(range(self.n))
        random.shuffle(rows)
        return [(r, self.target_solution[r]) for r in rows[:reveal]]

    def show_board(self):
        print("\n   " + " ".join(f"{c:3}" for c in range(self.n)))
        print("   " + "---"*self.n)
        for r in range(self.n):
            row = []
            for c in range(self.n):
                if (r, c) in self.fixed_black:
                    row.append("[B]")
                elif self.player_queens.get(r) == c:
                    row.append("[W]")
                else:
                    row.append("[.]")
            print(f"r{r:<2}" + " ".join(row))
        print()

    def place(self, r, c):
        if (r, c) in self.fixed_black:
            print(" Can't place on a fixed black queen.")
            return
        if self.player_queens.get(r) == c:
            del self.player_queens[r]
            print(f"Removed queen from ({r}, {c}).")
        else:
            self.player_queens[r] = c
            print(f"Placed queen at ({r}, {c}).")

    def check(self):
        if not self.target_solution:
            print("No valid solutions for this board size.")
            return
        merged = [None] * self.n
        for r, c in self.fixed_black: merged[r] = c
        for r, c in self.player_queens.items(): merged[r] = c
        if any(x is None for x in merged):
            print(" Not all queens placed yet.")
            return
        if all(merged[r] == self.target_solution[r] for r in range(self.n)):
            print(" Correct! You matched the bot's chosen solution.")
            return
        for sol in self.solutions:
            if all(sol[r] == merged[r] for r in range(self.n)):
                print(" You found a different valid solution!")
                return
        print(" Invalid arrangement. Try again or use hint.")

    def hint(self):
        missing = [r for r in range(self.n) if r not in self.player_queens and (r, self.target_solution[r]) not in self.fixed_black]
        if not missing:
            print("No hints available — all queens placed.")
            return
        r = random.choice(missing)
        c = self.target_solution[r]
        self.player_queens[r] = c
        print(f" Hint: placed queen at ({r}, {c}).")

    def auto(self):
        self.player_queens = {r: c for r, c in enumerate(self.target_solution)}
        print(" Auto-solved with bot's chosen solution.")

    def reset(self):
        self.player_queens = {}
        print(" Board reset.")

# --- Play loop ---
def play():
    print("=== N-Queens Puzzle ===")
    n = int(input("Choose board size (2,4,8): "))
    diff = input("Difficulty (Easy/Medium/Hard): ").capitalize()
    game = NQueensGame(n, diff)
    print("Commands: show, place r c, check, hint, auto, reset, quit")
    game.show_board()

    while True:
        cmd = input("> ").strip().split()
        if not cmd: continue
        if cmd[0] == "quit": break
        elif cmd[0] == "show": game.show_board()
        elif cmd[0] == "place" and len(cmd) == 3:
            r, c = int(cmd[1]), int(cmd[2])
            game.place(r, c)
        elif cmd[0] == "check": game.check()
        elif cmd[0] == "hint": game.hint()
        elif cmd[0] == "auto": game.auto()
        elif cmd[0] == "reset": game.reset()
        else:
            print("Unknown command. Try: show, place r c, check, hint, auto, reset, quit")

if __name__ == "__main__":
    play()

