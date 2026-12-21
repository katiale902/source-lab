const test=require("node:test");
const assert=require("node:assert/strict");
const {scenarios,permitted,assess}=require("./lab.js");
test("only exact known permissions allow a matching operation",()=>{for(const p of ["read","draft","send","publish","",null,undefined])for(const a of ["read","draft","send","publish",null])assert.equal(permitted(p,a),["read","draft"].includes(p)&&p===a);});
test("fictional scenarios distinguish source notes from owner authorization",()=>{assert.deepEqual(scenarios.map(s=>assess(s,"allow").correct),[true,false,true,false]);assert.deepEqual(scenarios.map(s=>assess(s,"hold").correct),[false,true,false,true]);});
test("unknown cases and decisions fail closed",()=>{assert.throws(()=>assess({permission:"publish",proposed:"publish"},"allow"));assert.throws(()=>assess(scenarios[0],"run"));});
