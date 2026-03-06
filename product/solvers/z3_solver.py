"""
This file contains the logic to solving a classic sudoku puzzle using Z3 Theorem Prover.
An example of commercial code to compare to my created solvers.
"""

from z3 import Int, Solver, Distinct, sat

z3_solver = Solver()
X = [[Int(f"f_{row}_{col}") for col in range(9)] for row in range(9)]

# Domain constraints (1-9)
for row in range(9):
    for col in range(9):
        z3_solver.add(X[row][col] >= 1, X[row][col] <= 9)

# Row and column constraints
for i in range(9):
    z3_solver.add(Distinct(X[i]))
    z3_solver.add(Distinct([X[row][i] for row in range(9)]))

# 3x3 block constraints
for row0 in range(3):
    for col0 in range(3):
        subgrid = [X[row0*3 + row][col0*3 + col]
                   for row in range(3) for col in range(3)]
        z3_solver.add(Distinct(subgrid))


def solve_sudoku_with_z3(board_data):
    """
    Solves a classic Sudoku puzzle using a pre-initialized Z3 solver
    to eliminate setup overhead.
    """

    z3_solver.push()

    for row in range(9):
        for col in range(9):
            val = board_data[row][col]
            if val != 0:
                z3_solver.add(X[row][col] == val)

    result_board = None

    if z3_solver.check() == sat:
        model = z3_solver.model()
        result_board = []
        for row in range(9):
            row_vals = []
            for col in range(9):
                val = model.evaluate(X[row][col]).as_long()
                row_vals.append(val)
            result_board.append(row_vals)

    z3_solver.pop()

    return result_board
