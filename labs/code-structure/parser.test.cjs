const {test} = require("node:test");
const assert = require("node:assert/strict");
const {parse} = require("./parser.js");
test("multiplication binds first", () => { const t=parse("a+2*b").tree; assert.equal(t.operator,"+"); assert.equal(t.right.operator,"*"); });
test("parentheses override precedence", () => { const t=parse("(a+2)*b").tree; assert.equal(t.operator,"*"); assert.equal(t.left.operator,"+"); });
test("subtraction is left associative", () => assert.equal(parse("a-b-c").tree.left.operator,"-"));
test("token columns", () => assert.deepEqual(parse(" a + 2").tokens.map(t=>t.column),[2,4,6]));
test("rejects invalid syntax", () => { for(const input of ["", "a(", "(a", "a+", "a b", "alert(1)", "x=2","<script>"]) assert.throws(()=>parse(input)); });
test("bounds text, nesting and token count", () => { for(const input of ["a".repeat(257),"(".repeat(17)+"a"+")".repeat(17),"a+".repeat(41)+"a"]) assert.throws(()=>parse(input)); });
