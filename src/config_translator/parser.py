"""Syntax parsing module using Lark."""
import os
from lark import Lark


def get_grammar_path() -> str:
    """Returns absolute path to the grammar file."""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(current_dir, "grammar.lark")


def parse_code(source_code: str):
    """Parses source code into an AST using Lark."""
    with open(get_grammar_path(), "r", encoding="utf-8") as file:
        grammar = file.read()
    parser = Lark(grammar, parser="lalr")
    return parser.parse(source_code)