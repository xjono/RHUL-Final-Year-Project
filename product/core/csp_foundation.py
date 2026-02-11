"""
This is a standalone python file that defines the structure of any constraint satisfaction problem. 
It is so that my solvers can be used universally in any other CSP scenario and prove how they work.
"""
import numpy as np


class CSP:
    """
    This is the base CSP class that problems can adhere to, making sure they follow a defined structure.
    """

    def __init__(self, variables, domains, neighbours, constraints):
        """
        Initialises the CSP, consisiting of these key determining factors.

        Args:
            variables: List of the values within the problem
            domains: Dict to display the range of the variables in the problem
            neighbours: Dict mapping how a variable is related to other variables using a set
            constraints: A function for the rules of the CSP when assigning a variable 
        """
        self.variables = variables
        self.domains = domains
        self.neighbours = neighbours
        self.constraints = constraints

        self.values = {v: 0 for v in variables}

    def is_consistent(self, X0, x, X1, y):
        """
        Checks if assigning value x to X0 and y to X1 violates any rules. 
        """
        return self.constraints(X0, x, X1, y)
