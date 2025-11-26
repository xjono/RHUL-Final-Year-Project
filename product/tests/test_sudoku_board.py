"""
Testing the sudoku board logic.
"""

import numpy as np
import pytest
from product.core.sudoku_board import SudokuBoard


def test_board_initialisation():
    """Tests that a sudoku board exists"""
    board = SudokuBoard()
    assert board.grid.shape == (9, 9)
    assert np.sum(board.grid) == 0


def test_row_validation():
    """Tests that a is_valid_move function can detect a duplicate in the same row"""
    board = SudokuBoard()
    board.grid[0, 0] = 5
    is_valid = board.is_valid_move(row=0, col=6, chosen_num=5)

    assert is_valid == False


def test_column_validation():
    """Tests that a is_valid_move function can detect a duplicate in the same column"""
    board = SudokuBoard()
    board.grid[0, 4] = 9
    is_valid = board.is_valid_move(row=0, col=4, chosen_num=9)

    assert is_valid == False


def test_inner_3x3_box_validation():
    """Tests that a is_valid_move function can detect a duplicate in the same 3x3 box"""
    board = SudokuBoard()
    board.grid[0, 0] = 3
    is_valid = board.is_valid_move(row=1, col=1, chosen_num=3)

    assert is_valid == False


def test_place_validation():
    """Tests that a place_number function has the correct logic and validation"""
    board = SudokuBoard()
    board.grid[0, 0] = 6

    # check if it will return False when trying to place a number ontop of an already existing one
    assert board.place_number(0, 0, 5) == False
    # check if it will return False when trying to place the same number on the same row
    assert board.place_number(0, 1, 6) == False
    # check if it will return True for a valid move
    assert board.place_number(0, 1, 9) == True
