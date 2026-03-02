"""
This file contains the logic to solving any CSP puzzle using AC3 (Arc Consistency algorithm #3).
"""

from collections import deque
from core.csp_foundation import CSP


def ac3(csp: CSP):
    """
    Main AC-3 solver.
    This function prunes the domains of variables in the CSP to ensure arc consistency.

    Args:
        csp: An instance of a CSP using the foundation class.

    Returns:
        bool: True if arc consistency is maintained, False if domain becomes empty.
    """

    # Creates a queue of all variable pairs in the CSP
    queue = deque([(Xi, Xj)
                  for Xi in csp.variables for Xj in csp.neighbours[Xi]])

    # Loops through every pair and looks at their domains to see if any pruning can happen
    while queue:
        (Xi, Xj) = queue.popleft()
        if revise(csp, Xi, Xj):
            if not csp.domains[Xi]:
                return False

            for Xk in csp.neighbours[Xi]:
                if Xk != Xj:
                    queue.append((Xk, Xi))

    # Checks if any variable's domain has been reduced to a single value to use
    for var in csp.variables:
        if len(csp.domains[var]) == 1:
            csp.values[var] = csp.domains[var][0]

    return True


def revise(csp, Xi, Xj):
    """
    Prunes values from domain of Xi that have no supporting values in Xj. 

    Returns:
        bool: True if values were removed, False otherwise.
    """
    revised = False

    for x in list(csp.domains[Xi]):

        if not any(csp.is_consistent(Xi, x, Xj, y) for y in csp.domains[Xj]):

            csp.domains[Xi].remove(x)
            revised = True

    return revised
