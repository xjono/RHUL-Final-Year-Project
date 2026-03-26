"""
This is an adapter python file that uses the defined structure of a CSP. 
Once the user requests for the problem to be solved it will turn it into a CSP form using the grid data.
"""

from core.csp_foundation import CSP
from core.sudoku_board import SudokuBoard


def board_to_CSP(sudoku_board: SudokuBoard):
    """
    Translates a SudokuBoard Object into a CSP instance handling any "perfect square" N x N sudoku puzzle (4x4, 9x9, 16x16, ...).

    Args:
        sudoku_board (SudokuBoard): the sudoku grid data
    """

    size = len(sudoku_board.get_grid())

    box_size = int(size ** 0.5)

    # Every cell coordinate in a sudoku grid (0,0) to (size, size)
    variables = [(r, c) for r in range(size) for c in range(size)]

    # If the cell is empty (0), the domain is [1 to size], if pre-filled then a list containing only that specific value
    domains = {}
    for r in range(size):
        for c in range(size):
            val = sudoku_board.get_value(r, c)
            if val == 0:
                domains[(r, c)] = list(range(1, size + 1))
            else:
                domains[(r, c)] = [val]

    # The constraint network, to facilitate constraint propogation
    # creates a set for each variable to note its neighbours, useful to avoid duplicates
    neighbours = {v: set() for v in variables}
    for r, c in variables:
        # This is for the Row and Column neighbours in a sudoku puzzle
        for i in range(size):
            if i != c:
                neighbours[(r, c)].add((r, i))
            if i != r:
                neighbours[(r, c)].add((i, c))

        # This is for the inner box neighbours (3x3 for example in Classic 9x9 Sudoku)
        box_row = (r // box_size) * box_size
        box_col = (c // box_size) * box_size
        for i in range(box_row, box_row + box_size):
            for j in range(box_col, box_col + box_size):
                if (i, j) != (r, c):
                    neighbours[(r, c)].add((i, j))

        # The general sudoku constraint checking if a value is the same (True if the solution is consistent)
        def sudoku_constraint(var1, val1, var2, val2):
            """
            The constraint (Binary constraint)
            """
            return val1 != val2

    return CSP(variables, domains, neighbours, sudoku_constraint)


def update_board_from_csp(sudoku_board, csp):
    """
    Updates the sudoku_board from the result achieved using a csp solver.

    Args:
        sudoku_board: The Sudoku Board instance used for the GUI
        csp: The CSP of it after a solver has run.
    """

    for (row, col) in csp.variables:
        val = csp.values.get((row, col), 0)
        if val != 0:
            sudoku_board.grid[row, col] = val

    return sudoku_board.get_grid()
