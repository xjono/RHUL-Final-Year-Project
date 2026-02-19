"""
This file contains the logic to solving any CSP puzzle using backtracking and recursion.
"""


from core.csp_foundation import CSP


def backtracking(csp: CSP):
    """
    Entry point for the backtracking with recursion solver.

    Args:
        csp: An instance of a CSP using the foundation class.

    Returns:
        bool: True if a valid assignment is found, False if the search space is exhausted without a solution.
    """

    return recursive_backtracking(csp)


def select_unassigned_variable(csp):
    """
    Finds the next variable that has no value. 
    It uses a MRV Heuristic (Minimum Remaining Values). Instead of picking the first empty cell, it picks the cell with the smallest domain.

    Args:
        csp: An instance of a CSP using the foundation class.
    """

    unassigned_vars = []

    for v in csp.variables:
        if csp.values[v] == 0:
            unassigned_vars.append(v)

    if not unassigned_vars:
        return None

    # Starting with an empty variable with the smallest domain will reduce the amount of backtracking drastically
    return min(unassigned_vars, key=lambda var: len(csp.domains[var]))


def is_consistent_with_assignment(csp, var, value):
    """
    Checks if assigning a value to a variable conflicts with any neighbours.

    Args:
        csp: An instance of a CSP using the foundation class.
        var: Current variable being checked
        value: Current test value assigned to var

    Returns:
        bool: True if the value works, False if it conflicts with a neighbouring value
    """

    for neighbour in csp.neighbours[var]:
        if csp.values[neighbour] != 0:
            if not csp.is_consistent(var, value, neighbour, csp.values[neighbour]):
                return False
    return True


def recursive_backtracking(csp: CSP):
    """
    This function initializes the recursive search process (DFS) to find a complete and consitent solution.

    Args:
        csp: An instance of a CSP using the foundation class.

    Returns:
        bool: True if a valid assignment is found, False if a conflict is detected, triggering a backtrack. 
    """

    var = select_unassigned_variable(csp)

    # Base case: there are no empty cells, so the puzzle is complete
    if var is None:
        return True

    # Tries every value in the variables domain
    for value in csp.domains[var]:
        if is_consistent_with_assignment(csp, var, value):
            csp.values[var] = value

            # Recursive step
            if recursive_backtracking(csp):
                return True

            # Backtracking case: when the value placed does not lead to any next valid step
            csp.values[var] = 0

    # Backtrack trigger
    return False
