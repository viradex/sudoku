"""
app.py

Startup code of the application.
"""

from sudoku import *


def run() -> None:
    gen = SudokuGenerator()
    gen.generate_board()

    board = gen.board
    print("\n+-------+-------+-------+")

    for r in range(9):
        row = "| "

        for c in range(9):
            value = board[r][c]
            row += f"{value if value != 0 else '.'} "

            if (c + 1) % 3 == 0:
                row += "| "

        print(row)

        if (r + 1) % 3 == 0:
            print("+-------+-------+-------+")
