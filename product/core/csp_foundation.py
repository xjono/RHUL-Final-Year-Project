"""
This is a standalone python file that defines the strucutre of any constraint satisfaction problem. 
It is so that my solvers can be used universally in any other CSP scenario and prove how they work.
"""


class CSP:
    """
    This is the base CSP class that problems can adhere to, making sure they follow a defined structure.
    """

    def __innit__(self, variables, domains, constraints):
        """
        Initialises the CSP, consisiting of these three key determining factors.

        Args:
            variables: the values within the problem
            domains: the range of the variables in the problem
            constraints: the rules to follow when assigning a variable 
        """
        self.variables = variables
        self.domains = domains
        self.constraints = constraints
