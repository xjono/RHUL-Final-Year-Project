"""
This is a basic standalone validator for my current sudoku puzzle.
"""

import numpy as np


class SudokuValidator:
    """
    This is the sudoku validator class that works by checking to see if the current puzzle state has conflicting constraints.
    """

    def is_valid(self, board: np.ndarray) -> bool:
        """
        Function to see if the sudoku board is in a valid state, where no rules are broken

        Args:
            board (numpy.ndarray): sudoku board 
        Returns:
            bool: if the board is valid or not
        """

        for row in range(9):
            seen = set()
            for i in range(9):
                if board[row, i] == 0:
                    continue
                if board[row, i] in seen:
                    return False
                seen.add(board[row, i])

        for col in range(9):
            seen = set()
            for i in range(9):
                if board[i, col] == 0:
                    continue
                if board[i, col] in seen:
                    return False
                seen.add(board[i, col])

        for square in range(9):
            seen = set()
            for i in range(3):
                for j in range(3):
                    row = (square//3) * 3 + i
                    col = (square % 3) * 3 + j
                    if board[row, col] == 0:
                        continue
                    if board[row, col] in seen:
                        return False
                    seen.add(board[row, col])
        return True
