const {test}=require("node:test");
const assert=require("node:assert/strict");
const {attachPrototype}=require("./prototype.js");
function fixture(hash){
 const events={};const focus=[];
 const routes=["overview","events","contact"];
 const links=routes.map(route=>({dataset:{route},attrs:{},setAttribute(k,v){this.attrs[k]=v},removeAttribute(k){delete this.attrs[k]}}));
 const panes=routes.map(id=>({id,hidden:false,querySelector(){return {setAttribute(){},focus(){focus.push(id)}}}}));
 const win={location:{hash},addEventListener(k,fn){events[k]=fn}};
 const doc={querySelectorAll:s=>s.includes("nav")?links:panes};
 attachPrototype(doc,win);
 return {win,events,focus,links,panes,visible:()=>panes.filter(p=>!p.hidden).map(p=>p.id)};
}
test("initial fragment and fallback",()=>{
 assert.deepEqual(fixture("#events").visible(),["events"]);
 assert.deepEqual(fixture("#<script>").visible(),["overview"]);
 assert.deepEqual(fixture("").visible(),["overview"]);
});
test("hash navigation and restored history focus the visible pane",()=>{
 const s=fixture("");
 s.win.location.hash="#contact";s.events.hashchange();
 assert.deepEqual(s.visible(),["contact"]);assert.deepEqual(s.focus,["contact"]);
 assert.equal(s.links[2].attrs["aria-current"],"page");assert.equal(s.links[0].attrs["aria-current"],undefined);
 s.win.location.hash="#overview";s.events.hashchange();
 assert.deepEqual(s.visible(),["overview"]);assert.deepEqual(s.focus,["contact","overview"]);
});
