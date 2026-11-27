"""Module for evaluating AST and constants."""
from lark import Tree


class Evaluator:
    """Evaluates the parsed AST into a Python dictionary."""

    def __init__(self):
        """Initializes the variables storage."""
        self.variables = {}

    def evaluate(self, tree: Tree) -> dict:
        """Starts the evaluation process."""
        for stmt in tree.children:
            self._eval_statement(stmt)
        return self.variables

    def _eval_statement(self, stmt: Tree) -> None:
        """Evaluates a single statement."""
        name = str(stmt.children[0])
        val_node = stmt.children[1]
        self.variables[name] = self._eval_value(val_node)

    def _eval_value(self, val_node: Tree):
        """Evaluates a value node."""
        if val_node.data == "number":
            return int(val_node.children[0])
        if val_node.data == "string":
            return str(val_node.children[0]).strip("'")
        if val_node.data == "array":
            return [self._eval_value(v) for v in val_node.children]
        if val_node.data == "dict":
            return self._eval_dict(val_node)
        if val_node.data == "expr":
            return self._eval_expr(val_node.children[0])
        return None

    def _eval_dict(self, dict_node: Tree) -> dict:
        """Evaluates a dictionary node."""
        res = {}
        for stmt in dict_node.children:
            name = str(stmt.children[0])
            res[name] = self._eval_value(stmt.children[1])
        return res

    def _eval_expr(self, expr_node: Tree):
        """Evaluates prefix expressions like ^(+ A 1) or ^(sort A)."""
        op = str(expr_node.children[0])
        if op == "+":
            name = str(expr_node.children[1])
            num_node = expr_node.children[2]
            num_val = int(num_node.children[0])
            return self.variables[name] + num_val
        if op == "sort":
            name = str(expr_node.children[1])
            return sorted(self.variables[name])
        return None