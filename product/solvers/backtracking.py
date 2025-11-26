"""
This file contains the logic to solving a sudoku puzzle using backtracking and recursion.
"""


from product.core.sudoku_board import *


class BackTrackingSolver():
    """
    Backtracking and recursive solver
    """

    def find_empty_cell(self, board):
        """
        Helper function that searches the grid for the first empty cell to use.

        Args:
            board (numpy.ndarray): sudoku board
        """
        grid = board.get_grid()

        for row in range(9):
            for col in range(9):
                if grid[row, col] == 0:
                    return (row, col)
        return None

    def solve(self, board):
        """
        Function that solves the sudoku puzzle.
        """
        cell = self.find_empty_cell(board)

        # Base case: there are no empty cells, so the puzzle is complete
        if not cell:
            return True

        row, col = cell

        for num in range(1, 10):
            # place_number has validation logic within
            if board.place_number(row, col, num):
                # Recursive step
                if self.solve(board):
                    return True
                # Backtracking case: when the value placed does not lead to any next valid step
                board.remove_number(row, col)

        # There was no solution
        return False
