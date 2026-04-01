"""
This is a basic standalone validator for my current sudoku puzzle.
"""

import numpy as np


class SudokuValidator:
    """
    This is the sudoku validator class that works by checking to see if the current puzzle state has conflicting constraints.
    Currently it is made only for perfect square sudoku puzzles so 4x4, 9x9, 16x16 etc..
    """

    def is_valid(self, board: np.ndarray) -> bool:
        """
        Function to see if the sudoku board is in a valid state, where no rules are broken

        Args:
            board (numpy.ndarray): sudoku board 
        Returns:
            bool: if the board is valid or not
        """

        size = board.shape[0]
        box_size = int(size ** 0.5)

        for row in range(size):
            seen = set()
            for i in range(size):
                if board[row, i] == 0:
                    continue
                if board[row, i] in seen:
                    return False
                seen.add(board[row, i])

        for col in range(size):
            seen = set()
            for i in range(size):
                if board[i, col] == 0:
                    continue
                if board[i, col] in seen:
                    return False
                seen.add(board[i, col])

        for square in range(size):
            seen = set()
            for i in range(box_size):
                for j in range(box_size):
                    row = (square//box_size) * box_size + i
                    col = (square % box_size) * box_size + j
                    if board[row, col] == 0:
                        continue
                    if board[row, col] in seen:
                        return False
                    seen.add(board[row, col])
        return True
