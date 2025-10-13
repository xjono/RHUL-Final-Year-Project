"""
Proof of concept programs: Solving the eight queens problem using backtracking.

Goal: Place 8 queens on a chessboard so that none "attack/threaten" each other. 
""" 

import numpy as np

# Chess board size
N = 8

def main():
    board = np.zeros((N, N), dtype=int)
    print(board)

if __name__ == "__main__":
    main()