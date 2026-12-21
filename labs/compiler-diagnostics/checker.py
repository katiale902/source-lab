"""Tiny static type checker for a fictional expression language (no execution)."""
import argparse
import ast
import json
from dataclasses import dataclass

# Function signature table: input types, output type.
SIGNATURES = {
    "add": (("Int", "Int"), "Int"),
    "join": (("Text", "Text"), "Text"),
    "negate": (("Bool",), "Bool"),
}
LITERAL_TYPES = {int: "Int", str: "Text", bool: "Bool"}
MAX_SOURCE = 512
MAX_DEPTH = 16


@dataclass(frozen=True)
class Diagnostic(Exception):
    code: str
    column: int
    message: str


def fail(code, node, message):
    # Python AST offsets are UTF-8 bytes; labels are explicitly byte columns.
    raise Diagnostic(code, node.col_offset + 1, message)


def infer(node, depth=0):
    if depth > MAX_DEPTH:
        fail("DEPTH", node, "Expression nests too deeply.")
    if isinstance(node, ast.Constant) and type(node.value) in LITERAL_TYPES:
        return LITERAL_TYPES[type(node.value)]
    if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name):
        fail("UNSUPPORTED", node, "Use only literals and named functions from the signature table.")
    name = node.func.id
    if name not in SIGNATURES:
        fail("UNKNOWN_FUNCTION", node.func, "Choose add, join, or negate.")
    inputs, output = SIGNATURES[name]
    if node.keywords or len(node.args) != len(inputs):
        fail("ARITY", node, f"{name} needs {len(inputs)} positional argument(s).")
    for index, (argument, expected) in enumerate(zip(node.args, inputs), 1):
        actual = infer(argument, depth + 1)
        if actual != expected:
            fail("TYPE", argument, f"Argument {index} of {name}: expected {expected}; got {actual}.")
    return output


def check(source):
    """Return an inferred type without evaluating any expression."""
    if type(source) is not str or len(source) > MAX_SOURCE or "\n" in source or "\r" in source:
        raise Diagnostic("INPUT", 1, "Use a single line of at most 512 characters.")
    try:
        tree = ast.parse(source, mode="eval")
    except SyntaxError as error:
        # SyntaxError.offset uses character positions; normalize to UTF-8 byte columns.
        column = len(source[:max(0, (error.offset or 1) - 1)].encode("utf-8")) + 1
        raise Diagnostic("SYNTAX", column, "Check quotes, parentheses and commas.") from None
    except (ValueError, RecursionError):
        raise Diagnostic("SYNTAX", 1, "Invalid or excessively nested expression.") from None
    return infer(tree.body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("expression")
    args = parser.parse_args()
    try:
        print(json.dumps({"ok": True, "type": check(args.expression)}))
    except Diagnostic as error:
        print(json.dumps({"ok": False, "code": error.code, "byte_column": error.column, "message": error.message}))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
