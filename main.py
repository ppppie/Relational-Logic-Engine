# ==========================================
# Main Driver Program
# By Maddie Taghon
# ==========================================

from lark import Lark
from parser_engine import ParserEngine
from boolean_encoder import (
    BooleanEncoder,
    exactly_one
)
from minisat_solver import MiniSatAnalyzer

# Parse Alloy File
print("=== Parsing Alloy File ===")
parser = ParserEngine("grammar.lark")
# ==========================================
# Parse Example Alloy Files
# ==========================================

example_files = [
    "examples/address_book.als",
    "examples/file_system.als",
    "examples/dag_model.als"
]

for file_name in example_files:

    print("\n===================================")
    print(f"Parsing: {file_name}")
    print("===================================\n")

    try:

        tree = parser.parse_file(file_name)

        print(tree.pretty())

    except Exception as e:

        print("Parser Error:")
        print(e)

# Create Boolean Encoding
print("\n=== Generating Boolean Variables ===")
encoder = BooleanEncoder(scope=3)
encoder.create_relation_variables(
    relation_name="owner",
    left_sig="User",
    right_sig="File"
)
encoder.print_variables()

#Generate CNF Clauses
# Example:
# User0 owns exactly one file.
# SAT Variables:
# 1 = owner_User0_File0
# 2 = owner_User0_File1
# 3 = owner_User0_File2
print("\n=== Generating CNF Clauses ===")
clauses = exactly_one([1, 2, 3])
for clause in clauses:
    print(clause)

# STEP 4: Solve Using MiniSAT
print("\n=== Running MiniSAT ===")
solver = MiniSatAnalyzer()
solver.add_clauses(clauses)
result = solver.solve()

# STEP 5: Interpret Result
if result:

    print("\nSATISFIABLE")
    print("Found valid model.\n")

    model = solver.get_model()

    print("SAT Assignment:")
    print(model)

else:

    print("\nUNSATISFIABLE")
    print("No valid model exists.")