"""
Testing the backtracking algorithm.
"""

import pytest
from product.core.sudoku_board import SudokuBoard
from product.solvers.backtracking import BackTrackingSolver


def test_backtracking_very_easy_solve():
    """
    Test to see if the solver can finish an almost complete sudoku puzle.
    """
    sudoku_puzzle = [  # in this puzzle two numbers are missing, in cell (0,0) there can only be a 1 and cell (0,1) there can only be a 2
        [0, 0, 6, 4, 3, 7, 9, 5, 8],
        [8, 9, 5, 6, 2, 1, 4, 7, 3],
        [3, 7, 4, 9, 8, 5, 1, 2, 6],
        [4, 5, 7, 1, 9, 3, 8, 6, 2],
        [9, 8, 3, 2, 4, 6, 5, 1, 7],
        [6, 1, 2, 5, 7, 8, 3, 9, 4],
        [2, 6, 9, 3, 1, 4, 7, 8, 5],
        [5, 4, 8, 7, 6, 9, 2, 3, 1],
        [7, 3, 1, 8, 5, 2, 6, 4, 9]
    ]

    board = SudokuBoard(sudoku_puzzle)
    solver = BackTrackingSolver()

    result = solver.solve(board)

    assert result == True
    assert board.get_value(0, 0) == 1
    assert board.get_value(0, 1) == 2
