"""
Testing my Backtracking with recursion algorithm.
"""

import numpy as np
import pytest
from core.sudoku_board import SudokuBoard
from core.sudoku_csp_adapter import board_to_CSP, update_board_from_csp
from solvers.backtracking_csp import backtracking
from core.csp_foundation import CSP


def test_backtracking_basic_solve():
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
    csp = board_to_CSP(board)

    success = backtracking(csp)

    assert success == True

    update_board_from_csp(board, csp)
    assert board.get_value(0, 0) == 1
    assert board.get_value(0, 1) == 2


def test_impossible_solve():
    """
    Test to see if the solver can recognise a puzzle is unsolvable.
    """

    board = SudokuBoard()

    board.grid[0, 0] = 1
    board.grid[0, 1] = 2
    board.grid[0, 2] = 3
    board.grid[0, 3] = 4
    board.grid[0, 4] = 5
    board.grid[0, 5] = 6
    board.grid[0, 6] = 7
    board.grid[0, 7] = 8
    board.grid[1, 8] = 9

    csp = board_to_CSP(board)

    result = backtracking(csp)
    assert result == False


def test_empty_solve():
    """
    Test to see if the solver can solve an empty grid.
    """

    board = SudokuBoard()

    csp = board_to_CSP(board)

    result = backtracking(csp)
    update_board_from_csp(board, csp)

    assert result == True

    # In an empty grid every value has a domain of 1-9
    # And the solver will start with the first cell with the first value in the domain, and so on...
    assert board.get_value(0, 0) == 1
    assert board.get_value(0, 1) == 2
    assert board.get_value(0, 2) == 3
    assert board.get_value(0, 3) == 4


def test_minimal_map_colouring():
    """
    Tests the solvers ability on a different CSP
    """
    variables = ['A', 'B', 'C', 'D']
    colours = ['Red', 'Green', 'Blue']
    domains = {v: colours[:] for v in variables}
    neighbours = {
        'A': {'B', 'C'},
        'B': {'A', 'C'},
        'C': {'A', 'B', 'D'},
        'D': {'C'}
    }

    def map_constraint(var1, val1, var2, val2):
        return val1 != val2

    colouring_map = CSP(variables, domains, neighbours, map_constraint)

    result = backtracking(colouring_map)

    a_colour = colouring_map.values['A']
    b_colour = colouring_map.values['B']
    c_colour = colouring_map.values['C']
    d_colour = colouring_map.values['D']

    assert result == True

    assert a_colour != b_colour
    assert a_colour != c_colour
    assert b_colour != c_colour
    assert d_colour != c_colour

    assert a_colour in colours
