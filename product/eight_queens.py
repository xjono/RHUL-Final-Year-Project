"""
Proof of concept programs: Solving the eight queens problem using backtracking.

Goal: Place 8 queens on a chessboard so that none "attack/threaten" each other. 
"""

import numpy as np


def solve_queens(board, row, cell_num) -> bool:
    """
    Solves the 8 queens problem using backtracking and recursion.

    Args:
        board (numpy.ndarray): 8x8 grid.
        row (int): Starting row. 
        cell_num (int): Number of cells (8)

    Returns:
        bool: updates the value of board.
    """

    # Base case: when we have 8 queens on the board
    if board.sum() == cell_num:
        return True

    # Loops through each cell in a row from 0-7
    for col in range(cell_num):
        if is_safe(board, row, col, cell_num):
            # Places the queen
            board[row, col] = 1

            # Recursive step: moves onto the next row
            if solve_queens(board, row + 1, cell_num):
                # When on the last row and finds a valid spot it will return True
                return True

            # Backtracking step: removes the previous queen and carries on
            board[row, col] = 0

    return False


def is_safe(board: np.ndarray, row: int, col: int, cell_num: int) -> bool:
    """
    Helper function to decide if a cell is suitable for a queen.

    Args:
        board (numpy.ndarray): 8x8 grid.
        row (int): Current row.
        col (int): Current column.
        cell_num (int): Number of cells (8)

    Returns:
        bool: True = safe, False = not safe.
    """

    # Checks the current column
    if (board[:, col].sum() >= 1):
        return False

    # We don't need to check the row as with every queen placed we move to a new row anyway

    # Checks the upper left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Checks the upper right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < cell_num:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    # We don't need to check the lower left and lower right diagonals becasue of the logic set

    return True


def main():
    """
    Main function.
    """
    cell_num = 8  # Chess board size, also equal to target number of queens

    # creates an empty 8x8 board
    board = np.zeros((cell_num, cell_num), dtype=int)
    row = 0  # on the board the rows and cols go from 0-7

    if solve_queens(board, row, cell_num):
        print(board)
    else:
        print("No solution found :(")


if __name__ == "__main__":
    main()
