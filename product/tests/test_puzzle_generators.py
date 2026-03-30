"""
Testing the random seed puzzle generator.
"""

import pytest
import numpy as np
from generate_puzzle.sudoku_generator_random import SudokuMutator
from generate_puzzle.sudoku_generator_single_solution import generate_puzzle
from core.validator import SudokuValidator


@pytest.fixture
def validator_fixt() -> SudokuValidator:
    """
    Provides a clean instance of SudokuValidator for each test.

    Returns:
        SudokuValidator: An initialized validator object. 
    """
    return SudokuValidator()


@pytest.fixture
def sudoku_random_gen_fixt() -> SudokuMutator:
    """
    Provides a clean instance of SudokuMutator for each test.

    Returns:
        SudokuMutator: An initialized sudoku puzzle creator. 
    """
    return SudokuMutator()


def test_multiple_clue_density(sudoku_random_gen_fixt, validator_fixt):
    """
    Test that the random generator creates a puzzle with the right amount of specified target clues.
    """
    easy_clues = 45
    hard_clues = 20
    no_clues = 0

    easy_grid = sudoku_random_gen_fixt.generate_new_puzzle(easy_clues)
    hard_grid = sudoku_random_gen_fixt.generate_new_puzzle(hard_clues)
    empty_grid = sudoku_random_gen_fixt.generate_new_puzzle(no_clues)

    assert np.count_nonzero(easy_grid) == 45
    assert np.count_nonzero(hard_grid) == 20
    assert np.count_nonzero(empty_grid) == 0

    # Sanity check: ensure the grids generated are valid
    assert validator_fixt.is_valid(easy_grid)
    assert validator_fixt.is_valid(hard_grid)
    assert validator_fixt.is_valid(empty_grid)


def test_single_solution(validator_fixt):

    # Note: using a very high amount of target clues to avoid waiting for a unique puzzle
    very_easy_grid = generate_puzzle(target_clues=70)

    assert np.count_nonzero(very_easy_grid) == 70
    assert validator_fixt.is_valid(very_easy_grid)
