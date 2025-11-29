"""
The basic sudoku logic for the solvers to work with and then display in the gui.
"""


import numpy as np


class SudokuBoard:
    """
    This is the base class for the Sudoku puzzle.
    """

    def __init__(self, inital_grid: np.ndarray = None):
        """
        Initialises the Sudoku board using numpy.

        Args:
            inital_grid (numpy.ndarray): base 9x9 sudoku grid
        """
        if inital_grid is not None:
            self.grid = np.array(inital_grid, dtype=int)
        else:
            self.grid = np.zeros((9, 9), dtype=int)

    def is_valid_move(self, row, col, chosen_num):
        """
        Helper function to validate the chosen_num chosen at the row, col cell.

        Args:
            row (int): the chosen row
            col (int): the chosen column
            chosen_num (int): possible candidate for the puzzle

        Returns:
            bool: if the move is valid
        """
        # checks the row to see if chosen_num is already present
        if chosen_num in self.grid[row, :]:
            return False

        # checks the column to see if chosen_num is already present
        if chosen_num in self.grid[:, col]:
            return False

        # checks the inner 3x3 box if the chosen_num already exists
        box_row = (row // 3) * 3
        box_col = (col // 3) * 3

        inner_box = self.grid[box_row: box_row + 3, box_col: box_col + 3]

        if chosen_num in inner_box:
            return False

        # if none of the above returned false then that means it is a valid move
        return True

    def is_valid_board(self):
        """
        Helper function to validate the whole board. 
        It will go through every existing value, temporarily remove it and see if it was a valid placement.

        Returns:
            bool: if the board is valid
        """
        for row in range(9):
            for col in range(9):
                num = self.grid[row, col]

                if num != 0:
                    self.grid[row, col] = 0  # temporary removal
                    # check if it was not a valid placement
                    if not self.is_valid_move(row, col, num):
                        self.grid[row, col] = num
                        return False
                    self.grid[row, col] = num
        return True

    def place_number(self, row, col, place_num):
        """
        Function to place the chosen_num at the (row, col) cell. It will only place the number if the cell is empty and it is a valid move.

        Args:
            row (int): the chosen row
            col (int): the chosen column
            chosen_num (int): possible candidate for the puzzle

        Returns:
            bool: if the place worked
        """
        if self.grid[row, col] == 0 and self.is_valid_move(row, col, place_num):
            self.grid[row, col] = place_num
            return True
        return False

    def remove_number(self, row, col):
        """
        Function to removes the chosen_num at the (row, col) cell.

        Args:
            row (int): the chosen row
            col (int): the chosen column
            chosen_num (int): possible candidate for the puzzle

        Returns:
            bool: if the remove worked
        """

        if self.grid[row, col] != 0:
            self.grid[row, col] = 0
            return True
        return False

    def get_grid(self):
        """
        Function that returns the current grid

        Returns:
            numpy.ndarray: the sudoku grid
        """
        return self.grid

    def get_value(self, row, col):
        """
        Function that gets the value in a specific cell
        """
        return self.grid[row, col]
