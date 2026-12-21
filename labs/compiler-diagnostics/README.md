# Investigation: catch the bug before execution

A fictional workflow engine uses a tiny expression language with three named functions. A test report says a Boolean was accepted where a number was required. Investigate how static checking can prevent this class of error before a program executes.

The reference checker uses Python's existing parser to construct an abstract syntax tree, then infers and validates a deliberately tiny set of expression types. It is not an Elm implementation, a full Python checker, a sandbox, or a production policy engine. It never evaluates the input, resolves external names, or executes functions. Python literal syntax is used for convenience.

## Run locally

From this directory, using Python 3.12 or newer:

```sh
python checker.py 'add(1, add(2, 3))'
python checker.py 'add(True, 3)'
python checker.py 'join("a", "b")'
python checker.py 'negate(False)'
python -m unittest -v
```

A valid result describes a type, not a computed value. A rejected expression returns exit code 1 with a stable diagnostic code, a 1-based byte column, and a corrective message.

## Investigation tasks

1. Compare the syntax tree for a valid expression and a malformed one. Explain parsing versus type checking.
2. Notice that Python's `isinstance(True, int)` is true. In a scratch copy replace the exact literal type lookup with an `isinstance` check that checks integers before Booleans. Find the failing regression test, then restore the original check.
3. Test wrong arity, an unknown name, and an unsupported expression. Explain why comparing argument types is more useful than executing arbitrary input.
4. Trace the nested expression from the inner call to the outer call. Describe how a pure inference function helps make a compiler predictable.
5. Add a fictional signature and a test for its allowed and rejected arguments. Keep it non-executing and local.

## Further reading

- [Elm compiler's compilation phases](https://github.com/elm/compiler/blob/main/compiler/src/Compile.hs): canonicalization, type checking, pattern validation and optimization.
- [Functional programming in Elm](https://github.com/evancz/functional-programming-in-elm): independent reading, not bundled here.

This lab is an original example inspired by general compiler concepts. No Elm compiler or book content is incorporated. The source file limit and depth limit are teaching guards, not a security guarantee for production input.
