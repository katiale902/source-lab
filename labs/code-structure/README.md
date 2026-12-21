# Code structure explorer

Open [index.html](index.html) locally. Predict how the parser groups `price + tax * quantity`, compare with `(price + tax) * quantity`, and inspect an incomplete expression. Tokens retain their one-based columns; the tree illustrates precedence and associativity. It is a deliberately tiny original grammar, not JavaScript or C. It does not resolve names, execute code or send any input anywhere.

Run `node --test labs/code-structure/parser.test.cjs` from the repository root. Inspired by the educational approach of [Eli Bendersky's compiler projects](https://github.com/eliben); no upstream code is incorporated.
