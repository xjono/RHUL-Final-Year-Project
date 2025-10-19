"""
Proof of concept programs: Solving the eight queens problem using backtracking.

Goal: Place 8 queens on a chessboard so that none "attack/threaten" each other. 
""" 

import numpy as np

# Chess board size which is also the target number of queens to be placed on the board
cell_num = 8
queens_placed = 0

def main():
    board = np.zeros((cell_num, cell_num), dtype=int)

    board[0,0] = 1 # base case
    col, row = 1, 0 # next col to go
    print(board)

def is_safe(board: np.ndarray, row: int, col: int) -> bool:
    if (board[row].sum() >= 1 or board[:, col].sum() >= 1): # checks the row and column
        return False
    
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0: # checks the upper left diagonal
        if (board[i][j] == 1):
            return False
        i -= 1
        j -= 1

    i, j = row - 1, col + 1
    while i >= 0 and j < cell_num: # checks the upper right diagonal
        if (board[i][j] == 1):
            return False
        i -= 1
        j += 1

    i, j = row + 1, col - 1
    while i < cell_num and j >= 0: # checks the lower left diagonal
        if (board[i][j] == 1):
            return False
        i += 1
        j -= 1

    i, j = row + 1, col + 1
    while i < cell_num and j < cell_num: # checks the lower right diagonal
        if (board[i][j] == 1):
            return False
        i += 1
        j += 1

    return True



if __name__ == "__main__":
    main()