"""
sudoku.py

A basic file for developing the engine and algorithm of Sudoku.
"""

import random


class SudokuGenerator:
    """Generate a fresh Sudoku board."""

    def __init__(self) -> None:
        self.board = None
        self.solver = SudokuSolver()

    def generate_board(self) -> None:
        """Generate a brand new random board, with no numbers removed yet."""
        self.board = self._generate_empty_board()
        self._fill_board(self.board)
        self._remove_numbers(self.board)

    def _generate_empty_board(self) -> list[list[int]]:
        """Generate an empty Sudoku board, represented by a 2D list, filled with 0s."""
        return [[0 for _ in range(9)] for _ in range(9)]

    def _fill_board(self, board: list[list[int]]) -> bool:
        """Recursive backtracking algorithm that fills empty cells one-by-one, undoing guesses when hitting a dead end."""
        for row in range(9):
            for col in range(9):
                if board[row][col] == 0:
                    numbers = list(range(1, 10))
                    random.shuffle(numbers)

                    for num in numbers:
                        if self.solver.is_valid(board, row, col, num):
                            # Tentatively place the number
                            board[row][col] = num

                            # Try to solve the rest of the board
                            if self._fill_board(board):
                                return True

                            # If the rest of the grid couldn't be solved, erase this guess
                            board[row][col] = 0

                    # No numbers worked, so trigger backtracking in previous cell
                    return False

        # Finished with zero 0s left, so the board is solved
        return True

    def _remove_numbers(
        self, board: list[list[int]], holes: int = 40
    ) -> list[list[int]]:
        """Remove numbers from a full Sudoku grid. Adjusting holes controls difficulty (lower for easy, higher for hard)."""
        cells = [(row, col) for row in range(9) for col in range(9)]
        random.shuffle(cells)

        removed = 0
        for row, col in cells:
            if removed >= holes:
                break

            backup = board[row][col]
            board[row][col] = 0

            # Check if the board still has strictly one solution
            if self.solver.count_solutions(board) != 1:
                board[row][col] = backup
            else:
                removed += 1

        return board


class SudokuSolver:
    def is_valid(self, board: list[list[int]], row: int, col: int, num: int) -> bool:
        """Checks if the number in the position is valid, that is, there is no duplicate in the 3x3 subgrid or in its row/column."""
        # Check if the number already exists in the row/column
        for i in range(9):
            if board[row][i] == num or board[i][col] == num:
                return False

        # Check if the number exists in the 3x3 subgrid
        start_row, start_col = (row // 3) * 3, (col // 3) * 3

        for r in range(start_row, start_row + 3):
            for c in range(start_col, start_col + 3):
                if board[r][c] == num:
                    return False

        return True

    def count_solutions(self, board: list[list[int]], limit: int = 2) -> int:
        """Counts the number of unique solutions in a Sudoku board."""
        for row in range(9):
            for col in range(9):
                # Find empty cell
                if board[row][col] == 0:
                    count = 0

                    # Try every possible number that is valid
                    for num in range(1, 10):
                        if self.is_valid(board, row, col, num):
                            # Temporarily place number and checks whether it leads to a completed board
                            board[row][col] = num
                            count += self.count_solutions(board, limit)
                            board[row][col] = 0

                            if count >= limit:
                                return count

                    return count

        return 1
