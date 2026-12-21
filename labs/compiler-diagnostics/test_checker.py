import unittest
from checker import check, Diagnostic

class CheckerTests(unittest.TestCase):
    def reject(self, expression, code):
        with self.assertRaises(Diagnostic) as context:
            check(expression)
        self.assertEqual(context.exception.code, code)
        self.assertGreaterEqual(context.exception.column, 1)
        return context.exception

    def test_valid_types_and_nested_calls(self):
        self.assertEqual(check("add(1, add(2, 3))"), "Int")
        self.assertEqual(check('join("a", "b")'), "Text")
        self.assertEqual(check("negate(False)"), "Bool")

    def test_bool_is_not_int(self):
        issue = self.reject("add(True, 3)", "TYPE")
        self.assertEqual(issue.column, 5)
        self.assertIn("expected Int; got Bool", issue.message)

    def test_arity_and_keywords(self):
        self.reject("add(1)", "ARITY")
        self.reject("add(a=1, b=2)", "ARITY")

    def test_unrecognized_function(self):
        self.reject("unknown(1)", "UNKNOWN_FUNCTION")

    def test_unsupported_expressions(self):
        for value in ("obj.method()", "[1, 2]", "1 + 2", "add(*[1,2])", "lambda: 1"):
            self.reject(value, "ARITY" if value.startswith("add(") else "UNSUPPORTED")

    def test_no_execution_and_syntax(self):
        self.reject('__import__("os")', "UNKNOWN_FUNCTION")
        self.reject("add(1,", "SYNTAX")

    def test_input_and_depth_limits(self):
        self.reject("1" * 513, "INPUT")
        self.reject("negate(" * 20 + "True" + ")" * 20, "DEPTH")

if __name__ == "__main__":
    unittest.main()
