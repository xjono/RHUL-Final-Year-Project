"""
Proof of concept programs: Solving the eight queens problem using backtracking.

Goal: Place 8 queens on a chessboard so that none "attack/threaten" each other. 
""" 

import numpy as np

# Chess board size, also equal to target number of queens
cell_num = 8

def main():
    board = np.zeros((cell_num, cell_num), dtype=int) # creates an empty 8x8 board
    row = 0 # on the board the rows and cols go from 0-7
    if (solve_queens(board, row)):
        print(board)
    else:
        print("No solution found :(")

def solve_queens(board, row):
    if (board.sum() == cell_num): # base case, when we have 8 queens on the board
        return True
    
    for col in range(cell_num): # this loops through each individual cell in a row from 0-7
        if (is_safe(board, row, col)):
            board[row,col] = 1

            if (solve_queens(board, row +1)): #Starts recursively going through each row
                return True # when it reaches the last row and finds a valid spot it will call True, causing all the previous steps to be True and completing the board
            
            board[row,col] = 0 # backtracking step, erases the previous queen and checks if another queen can be placed in the same row as previous one didn't work



def is_safe(board: np.ndarray, row: int, col: int) -> bool: # True = safe, False = not safe
    if (board[:, col].sum() >= 1): # checks the current column, we don't need to check the row as with every queen placed we move to a new row anyway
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

    # we don't need to check the lower left and lower right diagonals as there will never be a case where a queen is placed below the current one we are placing

    return True



if __name__ == "__main__":
    main()