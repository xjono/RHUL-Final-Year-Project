"""
Testing the sudoku board logic.
"""

import numpy as np
import pytest
from core.sudoku_board import SudokuBoard


@pytest.fixture
def sudoku_board() -> SudokuBoard:
    """
    Provides a clean instance of SudokuBoard for each test.

    Returns:
        SudokuBoard: An initialized sudoku object. 
    """
    return SudokuBoard()


def test_board_initialisation(sudoku_board):
    """Tests that a sudoku board exists"""
    assert sudoku_board.grid.shape == (9, 9)
    assert np.sum(sudoku_board.grid) == 0


def test_row_validation(sudoku_board):
    """Tests that a is_valid_move function can detect a duplicate in the same row"""
    sudoku_board.grid[0, 0] = 5
    is_valid = sudoku_board.is_valid_move(row=0, col=6, chosen_num=5)

    assert is_valid == False


def test_column_validation(sudoku_board):
    """Tests that a is_valid_move function can detect a duplicate in the same column"""
    sudoku_board.grid[0, 4] = 9
    is_valid = sudoku_board.is_valid_move(row=3, col=4, chosen_num=9)

    assert is_valid == False


def test_inner_3x3_box_validation(sudoku_board):
    """Tests that a is_valid_move function can detect a duplicate in the same 3x3 box"""
    sudoku_board.grid[0, 0] = 3
    is_valid = sudoku_board.is_valid_move(row=1, col=1, chosen_num=3)

    assert is_valid == False


def test_place_validation(sudoku_board):
    """Tests that a place_number function has the correct logic and validation"""
    sudoku_board.grid[0, 0] = 6

    # check if it will return False when trying to place a number ontop of an already existing one
    assert sudoku_board.place_number(0, 0, 5) == False
    # check if it will return False when trying to place the same number on the same row
    assert sudoku_board.place_number(0, 1, 6) == False
    # check if it will return True for a valid move
    assert sudoku_board.place_number(0, 1, 9) == True


def test_remove(sudoku_board):
    """Tests that the remove function can change the board if deleting a non 0 cell"""
    sudoku_board.grid[5, 5] = 6

    # check if the grid is updated and we recieve a False when trying to clear an already empty cell
    assert sudoku_board.remove_number(1, 1) == False
    assert np.count_nonzero(sudoku_board.grid) == 1

    # check if the grid is updated and we confirm the remove_number worked
    assert sudoku_board.remove_number(5, 5) == True
    assert np.count_nonzero(sudoku_board.grid) == 0
