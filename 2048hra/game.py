import random
from animal import *
from dog import *
from cat import *
from game import *

SIZE = 4
CELL = 100
MARGIN = 5
WIDTH = HEIGHT = SIZE * CELL

class Game:
    def __init__(self):
        self.board = [[None]*SIZE for _ in range(SIZE)]
        self.player = "dog"
        self.spawn()

    def spawn(self):
        empty = [(r, c) for r in range(SIZE) for c in range(SIZE) if self.board[r][c] is None]
        if not empty:
            return
        r, c = random.choice(empty)
        self.board[r][c] = Dog(1) if self.player == "dog" else Cat(1)

    def move(self, dr, dc):
        moved = False

        def process_line(line):
            nonlocal moved
            original = list(line)
            line = [x for x in line if x is not None]
            i = 0
            while i < len(line) - 1:
                a = line[i]
                b = line[i + 1]

                res = a + b
                if res:
                    line[i] = res
                    del line[i + 1]
                    moved = True
                else:
                    fight = a - b
                    if fight:
                        line[i] = fight
                        del line[i + 1]
                        moved = True
                    else:
                        i += 1
                        continue
                i += 1

            line += [None] * (SIZE - len(line))

            if line != original:
                moved = True

            return line

        if dr != 0:
            for c in range(SIZE):
                col = [self.board[r][c] for r in range(SIZE)]
                if dr > 0:
                    col.reverse()

                new_col = process_line(col)

                if dr > 0:
                    new_col.reverse()

                for r in range(SIZE):
                    self.board[r][c] = new_col[r]

        elif dc != 0:
            for r in range(SIZE):
                row = list(self.board[r])
                if dc > 0:
                    row.reverse()

                new_row = process_line(row)

                if dc > 0:
                    new_row.reverse()

                self.board[r] = new_row

        self.player = "cat" if self.player == "dog" else "dog"
        self.spawn()

    def check_win(self):
        for row in self.board:
            for a in row:
                if isinstance(a, Dog) and a.level == 3:
                    return "PSI VYHRÁLI"
                if isinstance(a, Cat) and a.level == 3:
                    return "KOČKY VYHRÁLY"
        return None