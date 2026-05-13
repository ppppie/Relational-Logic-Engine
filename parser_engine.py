# ==========================================
# Parser Engine
# By Maddie Taghon
# ==========================================
# Loads the Alloy-style grammar
# and parses input files.
# ==========================================

from lark import Lark

class ParserEngine:

    # Constructor
    def __init__(self, grammar_file):

        # Load grammar rules
        with open(grammar_file) as f:
            grammar = f.read()

        # Create parser
        self.parser = Lark(grammar, start="start")

    # Parse File
    def parse_file(self, filename):

        with open(filename) as f:
            source_code = f.read()

        return self.parser.parse(source_code)