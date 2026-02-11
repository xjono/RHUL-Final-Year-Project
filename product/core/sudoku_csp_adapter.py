"""
This is an adapter python file that uses the defined structure of a CSP. 
Once the user requests for the problem to be solved it will turn it into a CSP form using the grid data.
"""

from core.csp_foundation import CSP
from core.sudoku_board import SudokuBoard


def board_to_CSP(sudoku_board: SudokuBoard):
    """
    Translates a SudokuBoard Object into a CSP instance. 

    Args:
        sudoku_board (SudokuBoard): the sudoku grid data
    """

    # Every cell coordinate in a sudoku grid (0,0) to (8,8)
    variables = [(r, c) for r in range(9) for c in range(9)]

    # If the cell is empty (0), the domain is [1-9], if pre-filled then a list containing only that specific value
    domains = {}
    for r in range(9):
        for c in range(9):
            val = sudoku_board.get_value(r, c)
            if val == 0:
                domains[(r, c)] = list(range(1, 10))
            else:
                domains[(r, c)] = [val]

    # The constraint network, to facilitate constraint propogation
    # creates a set for each variable to note its neighbours, useful to avoid duplicates
    neighbours = {v: set() for v in variables}
    for r, c in variables:
        # This is for the Row and Column neighbours in a sudoku puzzle
        for i in range(9):
            if i != c:
                neighbours[(r, c)].add((r, i))
            if i != r:
                neighbours[(r, c)].add((i, c))

        # This is for the 3x3 Box neighbours
        box_row = (r // 3) * 3
        box_col = (c // 3) * 3
        for i in range(box_row, box_row + 3):
            for j in range(box_col, box_col + 3):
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
