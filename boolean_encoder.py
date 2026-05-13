# ==========================================
# Boolean Encoder for Relational Logic
# By Maddie Taghon
# ==========================================
#
# This file converts Alloy-style relations
# into boolean variables that can later
# be translated into CNF for MiniSAT.
#
# Example:
# owner: User -> File
# becomes:
# owner_User0_File0
# owner_User0_File1
# owner_User1_File0
#
# Each possible tuple is represented
# as a unique boolean variable.
#
# TRUE  = relation exists
# FALSE = relation does not exist
# ==========================================


class BooleanEncoder:

    # Constructor
    #
    # scope = 3
    # Number of atoms allowed per signature.
    # variables:
    # Dictionary storing:
    #   variable_name : SAT_variable_number
    # counter:
    # Used to assign unique SAT variable IDs.

    def __init__(self, scope=3):

        self.scope = scope
        self.variables = {}
        self.counter = 1

    # Create Relation Variables
    # Generates boolean variables for every
    # possible tuple in a relation.
    #
    # Example:
    # owner: User -> File
    # Generates:
    # owner_User0_File0
    # owner_User0_File1
    # owner_User0_File2
    #
    # Each variable receives a unique
    # integer ID for SAT solving.
    def create_relation_variables(
        self,
        relation_name,
        left_sig,
        right_sig
    ):

        # Loop through all left-side atoms
        for i in range(self.scope):

            # Loop through all right-side atoms
            for j in range(self.scope):

                # Create variable name
                var_name = (
                    f"{relation_name}_"
                    f"{left_sig}{i}_"
                    f"{right_sig}{j}"
                )

                # Store mapping:
                self.variables[var_name] = self.counter

                # Increment SAT variable counter
                self.counter += 1

    # Print Variables
    # Displays all generated SAT variables.
    # Example Output:
    # 1: owner_User0_File0
    # 2: owner_User0_File1
    def print_variables(self):

        for name, number in self.variables.items():

            print(f"{number}: {name}")


# ==========================================
# CNF Encoding Functions
# ==========================================
# exactly_one()
#
# Creates CNF clauses enforcing that
# EXACTLY ONE variable is true.
#
# Example:
# Variables:
# [1, 2, 3]
#
# Meaning:
# Variable 1 OR Variable 2 OR Variable 3
# AND
# NOT both 1 and 2
# NOT both 1 and 3
# NOT both 2 and 3
#
# Result:
# [1, 2, 3]
# [-1, -2]
# [-1, -3]
# [-2, -3]

def exactly_one(vars_list):

    # Stores all CNF clauses
    clauses = []

    
    # At Least One Constraint
    # Example:
    # (1 OR 2 OR 3)
    # At least one variable must be true.
    clauses.append(vars_list)

    # At Most One Constraint
    # Example:
    # (~1 OR ~2)
    # (~1 OR ~3)
    # (~2 OR ~3)
    for i in range(len(vars_list)):

        for j in range(i + 1, len(vars_list)):

            clauses.append([
                -vars_list[i],
                -vars_list[j]
            ])

    # Return CNF clause list
    return clauses