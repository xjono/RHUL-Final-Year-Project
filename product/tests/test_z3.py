"""
Testing my Z3 Solver.
"""

import numpy as np
from solvers.z3_solver import solve_sudoku_with_z3
from core.sudoku_board import SudokuBoard
from core.validator import SudokuValidator


def test_z3_basic_solve():
    """
    Test to see if Z3 can correctly solve an almost filled Sudoku puzzle.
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

    result = solve_sudoku_with_z3(sudoku_puzzle)

    assert result is not None

    np_result = np.array(result)
    assert np.count_nonzero(np_result) == 81

    assert result[0][0] == 1
    assert result[0][1] == 2
    assert result[8][8] == 9  # control


def test_z3_impossible_solve():
    """
    Test to see if Z3 correctly identifies an unsatisfiable board.
    """

    board = SudokuBoard()

    board.grid[0, 0] = 5
    board.grid[0, 1] = 5  # Immediate conflict

    result = solve_sudoku_with_z3(board.get_grid())

    assert result is None


def test_z3_empty_zolve():
    """
    Test to see if Z3 can generate a valid sudoku solution from scratch.
    """
    board = SudokuBoard()
    validator = SudokuValidator()
    result = solve_sudoku_with_z3(board.get_grid())
    assert result is not None

    np_result = np.array(result)
    assert np.count_nonzero(np_result) == 81

    # Sanity check: ensure the solution does not break any constraints
    assert validator.is_valid(np_result)
