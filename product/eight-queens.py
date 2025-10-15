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

    # Sudo code to plan

    # 1 loop start (keep count of queens placed)
    # 2 place queen (+1 count)
    # 3 move up row
    # 4 place next queen in first "non threatned" cell (+1 count)
    # loop step 3-4 until no place for queen
    # if no available cell then remove previous queen (-1 count)
    # find next "non-threatned" cell on same previous row to place queen
    # go back to step 2 if queens placed != 8
    # end loop if queens placed = 8   

    #board[0,0] = 1 (the queen is placed in the top left)
    # so I will approach this by traversing left to right each rown and going down each row starting from the left most col (X, 0))

    # I think I need temporary x and y coordinates to traverse the board AND for the previous queens coordinates

    #while (queens_placed != cell_num):
    
    temp_x, temp_y = 0, 0
    count = place_queen(board, temp_x, temp_y, queens_placed)
    print(board)
    print(count)

def place_queen(board: np.ndarray, x: int, y: int, queens_placed): # This could return the queens coords to save them for later
    board[x,y] = 1
    queens_placed += 1
    return queens_placed

#def remove_queen():


if __name__ == "__main__":
    main()