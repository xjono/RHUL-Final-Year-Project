"""
Proof of concept programs: Solving the eight queens problem using backtracking.

Goal: Place 8 queens on a chessboard so that none "attack/threaten" each other. 
""" 

import numpy as np

# Chess board size which is also the target number of queens to be placed on the board
grid = 8

def main():
    board = np.zeros((N, N), dtype=int)
    queens_placed = 0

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

    while (queens_placed != grid):
        print()

if __name__ == "__main__":
    main()