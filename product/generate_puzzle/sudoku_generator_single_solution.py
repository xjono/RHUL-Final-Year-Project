"""
This file generates random sudoku puzzles for the GUI using recursive backtracking.
"""


import random
import numpy as np
from core.sudoku_board import SudokuBoard as BackendSudokuBoard


# target clues can be changed to set a certain difficulty
# for example if a puzzle will be "Easy, Medium or Hard" I can use corresponding values "45, 35, 25" to match the chosen difficulty
# (17 being the absolute minimum for a unique puzzle that has only one solution)
def generate_puzzle(target_clues):
    """
    Function that will generate a randomized complete puzzle and remove numbers until it has the set number of clues and has a unique solution. 
    Using a backtracking solver to check it is still unique and possible to solve at each stage.

    Args:
        target_clues (int): The desired number of remaining numbers (clues) on the board

    Returns:
        numpy.ndarray: 81 cell generated puzzle (but could be used for any size regular sudoku puzzle)
    """

    board = BackendSudokuBoard()
    random_full_board_generator(board)
    create_puzzle(board, target_clues)
    return board.get_grid()


def find_empty_cell(board):
    """
    Helper function that searches the grid for the first empty cell to use.

    Args:
        board (numpy.ndarray): sudoku board
    """
    grid = board.get_grid()

    num_row = board.grid.shape[0]
    num_col = board.grid.shape[1]

    for row in range(num_row):
        for col in range(num_col):
            if grid[row, col] == 0:
                return (row, col)
    return None


def random_full_board_generator(board):
    """
    Function that creates a full randomized board and able to generate different puzzles.

    Args:
        board (numpy.ndarray): sudoku board
    """
    cell = find_empty_cell(board)

    # Base case: there are no empty cells, so the puzzle is complete
    if not cell:
        return True

    row, col = cell

    nums = list(range(1, 10))  # possible candidates to fill the board
    random.shuffle(nums)

    for num in nums:
        # place_number has validation logic within
        if board.place_number(row, col, num):
            # Recursive step
            if random_full_board_generator(board):
                return True
            # Backtracking case: when the value placed does not lead to any next valid step
            board.remove_number(row, col)

    # There was no solution
    return False


def create_puzzle(board: BackendSudokuBoard, target_clues):
    """
    Takes a sudoku puzzle and randomly removes numbers until a puzzle with "target_clues" is reached.
    This function will check if the puzzle is still unique after each remove.

    Args:
        board (numpy.ndarray): sudoku board
        target_clues (int): number of populated cells "clues" to reach.
    """
    cells = [(r, c) for r in range(9)
             for c in range(9)]  # creates all cell indexes in a 9x9 sudoku
    random.shuffle(cells)

    for row, col in cells:
        # The puzzle has reached the set amount of target clues
        if np.count_nonzero(board.grid) <= target_clues:
            break
        removed_val = board.grid[row, col]
        board.remove_number(row, col)

        # if the number we removed makes the puzzle non unique
        if count_solutions(board) != 1:
            board.place_number(row, col, removed_val)  # we re-insert it


def count_solutions(board, limit=2):
    """
    Helper function for the unique solution check.
    It only needs to see if the sudoku puzzle has more than 1 solution making it non-unique.

    Args:
        board (numpy.ndarray): sudoku board
        limit (int): number of solutions needed to mark the puzzle as non-unique
    """
    solution_count = {"count": 0}
    recursive_solve(board, limit, solution_count)
    return solution_count["count"]


def recursive_solve(board, limit, solution_count):
    """
    Takes a sudoku board and recursively tries to solve it trying to spot if it has multiple solutions 

    Args:
        board (numpy.ndarray): sudoku board
        limit (int): number of solutions found  
    """
    if solution_count["count"] >= limit:
        return

    cell = find_empty_cell(board)
    if not cell:
        solution_count["count"] += 1
        return

    row, col = cell
    for num in range(1, 10):
        if board.place_number(row, col, num):
            recursive_solve(board, limit, solution_count)
            board.remove_number(row, col)
