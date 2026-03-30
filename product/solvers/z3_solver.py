"""
This file contains the logic to solving a classic sudoku puzzle using Z3 Theorem Prover.
An example of commercial code to compare to my created solvers.
"""

from z3 import Int, Solver, Distinct, sat

# Cache to store the pre-initialised Z3 solver for a set board size.
z3_solver_cache = {}


def get_or_create_z3_solver(size):
    """
    Retrieves a pre-built Z3 solver for the given board size, or creates one if it doesn't exist.
    This is to help with reducing overheard for testing.
    """
    if size in z3_solver_cache:
        return z3_solver_cache[size]

    z3_solver = Solver()
    X = [[Int(f"f_{row}_{col}") for col in range(size)] for row in range(size)]
    box_size = int(size ** 0.5)

    # Domain constraints (1 to size)
    for row in range(size):
        for col in range(size):
            z3_solver.add(X[row][col] >= 1, X[row][col] <= size)

    # Row and column constraints
    for i in range(size):
        z3_solver.add(Distinct(X[i]))
        z3_solver.add(Distinct([X[row][i] for row in range(size)]))

    # 3x3 block constraints
    for row0 in range(box_size):
        for col0 in range(box_size):
            subgrid = [X[row0 * box_size + row][col0 * box_size + col]
                       for row in range(box_size) for col in range(box_size)]
            z3_solver.add(Distinct(subgrid))

    z3_solver_cache[size] = (z3_solver, X)

    return z3_solver, X


def solve_sudoku_with_z3(board_data):
    """
    Solves a classic Sudoku puzzle using a pre-initialized Z3 solver
    to eliminate setup overhead.
    """

    size = len(board_data)
    z3_solver, X = get_or_create_z3_solver(size)

    z3_solver.push()

    for row in range(size):
        for col in range(size):
            val = board_data[row][col]
            if val != 0:
                z3_solver.add(X[row][col] == val)

    result_board = None

    if z3_solver.check() == sat:
        model = z3_solver.model()
        result_board = []
        for row in range(size):
            row_vals = []
            for col in range(size):
                val = model.evaluate(X[row][col]).as_long()
                row_vals.append(val)
            result_board.append(row_vals)

    z3_solver.pop()

    return result_board
