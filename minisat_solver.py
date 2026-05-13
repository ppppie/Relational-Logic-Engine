# ==========================================
# MiniSAT Solver Interface
# By Maddie Taghon
# ==========================================
# This file connects our generated CNF
# clauses to a SAT solver using PySAT.
#
# The solver determines whether the
# constraints are satisfiable.
#
# SAT   = A valid model exists
# UNSAT = No valid model exists
# ==========================================

from pysat.solvers import Minisat22


class MiniSatAnalyzer:

    # Constructor
    def __init__(self):

        # Create MiniSAT solver instance
        self.solver = Minisat22()
    
    # Add CNF Clauses
    # Each clause is added individually.
    # Example:
    # [1, 2, 3]
    # [-1, -2]
    def add_clauses(self, clauses):

        for clause in clauses:

            self.solver.add_clause(clause)

    # Solve SAT Problem
    # Returns:
    # True  = SAT
    # False = UNSAT
    def solve(self):

        return self.solver.solve()

    # Get SAT Model
    # Returns list of assignments:
    # Example:
    # [1, -2, 3]
    # Meaning:
    # Variable 1 = TRUE
    # Variable 2 = FALSE
    # Variable 3 = TRUE
    
    def get_model(self):

        return self.solver.get_model()