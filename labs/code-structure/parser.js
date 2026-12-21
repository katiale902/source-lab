// An intentionally small expression grammar. Parses text; never evaluates it.
(function (root) {
  "use strict";
  function parse(text) {
    if (typeof text !== "string" || text.length > 256) throw Error("Use at most 256 characters.");
    const tokens = [];
    let pos = 0;
    while (pos < text.length) {
      const rest = text.slice(pos);
      const whitespace = /^\s+/.exec(rest);
      if (whitespace) { pos += whitespace[0].length; continue; }
      const match = /^(?:[0-9]+|[A-Za-z_][A-Za-z_0-9]*|[+*()-])/.exec(rest);
      if (!match) throw Error("Unexpected character at column " + (pos + 1));
      tokens.push({ value: match[0], column: pos + 1 });
      pos += match[0].length;
      if (tokens.length > 80) throw Error("Use at most 80 tokens.");
    }
    let i = 0;
    const peek = () => tokens[i]?.value;
    const fail = message => { throw Error(message + " at column " + (tokens[i]?.column ?? text.length + 1)); };
    function atom(depth) {
      if (depth > 16) fail("Nesting limit reached");
      const value = peek();
      if (value === "(") {
        i++;
        const child = sum(depth + 1);
        if (peek() !== ")") fail("Expected closing parenthesis");
        i++;
        return child;
      }
      if (value && /^[0-9]+$/.test(value)) { i++; return { kind: "Number", value }; }
      if (value && /^[A-Za-z_]/.test(value)) { i++; return { kind: "Name", value }; }
      fail("Expected a number, name or parenthesis");
    }
    function product(depth) {
      let left = atom(depth);
      while (peek() === "*") { i++; left = { kind: "Binary", operator: "*", left, right: atom(depth) }; }
      return left;
    }
    function sum(depth) {
      let left = product(depth);
      while (peek() === "+" || peek() === "-") {
        const operator = tokens[i++].value;
        left = { kind: "Binary", operator, left, right: product(depth) };
      }
      return left;
    }
    const tree = sum(0);
    if (i !== tokens.length) fail("Unexpected token");
    return { tokens, tree };
  }
  if (typeof module === "object" && module.exports) module.exports = { parse };
  else root.labParser = { parse };
})(globalThis);
