"""
Testing the Arc Consistency #3 algorithm.
"""

import numpy as np
import pytest
from core.sudoku_board import SudokuBoard
from core.sudoku_csp_adapter import board_to_CSP, update_board_from_csp
from solvers.ac3 import ac3


def test_ac3_basic_pruning():
    """
    Tests if AC-3 can solve a 'Naked Single'. 
    If a row has 1-8, the last cell MUST be 9.
    """
    # Row 0 is missing only the number 9 at (0,8)
    sudoku_puzzle = [  # Constraint to ensure 9 isn't elsewhere in col
        [1, 2, 3, 4, 5, 6, 7, 8, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 0, 0, 0, 2],
        [0, 0, 0, 0, 0, 0, 0, 0, 3],
        [0, 0, 0, 0, 0, 0, 0, 0, 4],
        [0, 0, 0, 0, 0, 0, 0, 0, 5],
        [0, 0, 0, 0, 0, 0, 0, 0, 6],
        [0, 0, 0, 0, 0, 0, 0, 0, 7],
        [0, 0, 0, 0, 0, 0, 0, 0, 8]
    ]

    board = SudokuBoard(sudoku_puzzle)
    csp = board_to_CSP(board)

    success = ac3(csp)

    assert success == True
    assert 9 in csp.domains[(0, 8)]
    assert len(csp.domains[(0, 8)]) == 1

    update_board_from_csp(board, csp)
    assert board.get_value(0, 8) == 9


def test_ac3_inconsistency_detection():
    """
    Tests if AC-3 detects an impossible puzzle (two 1s in the same row).
    """
    board = SudokuBoard()
    board.grid[0, 0] = 1
    board.grid[0, 1] = 1  # Immediate conflict

    csp = board_to_CSP(board)

    result = ac3(csp)
    assert result == False


def test_ac3_domain_reduction():
    """
    Tests if AC-3 reduces domains even if it doesn't solve the cell.
    """
    board = SudokuBoard()
    board.grid[0, 0] = 1
    board.grid[0, 1] = 2

    csp = board_to_CSP(board)
    ac3(csp)

    # Cell (0,2) is in the same row as 1 and 2.
    # Its domain should no longer contain 1 or 2.
    assert 1 not in csp.domains[(0, 2)]
    assert 2 not in csp.domains[(0, 2)]
    assert len(csp.domains[(0, 2)]) == 7
