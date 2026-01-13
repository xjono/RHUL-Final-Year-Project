"""
Testing the sudoku validator logic.
"""

import pytest
from core.validator import SudokuValidator
from core.sudoku_board import SudokuBoard


@pytest.fixture
def validator_fixt() -> SudokuValidator:
    """
    Provides a clean instance of SudokuValidator for each test.

    Returns:
        SudokuValidator: An initialized validator object. 
    """
    return SudokuValidator()


@pytest.fixture
def sudoku_board() -> SudokuBoard:
    """
    Provides a clean instance of SudokuBoard for each test.

    Returns:
        SudokuBoard: An initialized sudoku object. 
    """
    return SudokuBoard()


def test_validator_empty_board(sudoku_board, validator_fixt):
    """
    Tests that the validator works on an empty board.
    """
    assert validator_fixt.is_valid(sudoku_board.get_grid())


def test_validator_conflict_row(sudoku_board, validator_fixt):
    """
    Tests that the validator function can detect a duplicate in the same row.
    """
    chosen_row = 3

    sudoku_board.grid[chosen_row, 1] = 9
    sudoku_board.grid[chosen_row, 6] = 9

    assert not validator_fixt.is_valid(sudoku_board.get_grid())


def test_validator_conflict_column(sudoku_board, validator_fixt):
    """
    Tests that the validator function can detect a duplicate in the same column.
    """
    chosen_col = 4

    sudoku_board.grid[0, chosen_col] = 1
    sudoku_board.grid[8, chosen_col] = 1

    assert not validator_fixt.is_valid(sudoku_board.get_grid())


def test_validator_conflict_inner_3x3_box(sudoku_board, validator_fixt):
    """
    Tests that the validator function can detect a duplicate in the same inner 3x3 box.
    """
    sudoku_board.grid[3, 3] = 1
    sudoku_board.grid[5, 5] = 1

    assert not validator_fixt.is_valid(sudoku_board.get_grid())
