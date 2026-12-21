"use strict";
const scenarios = [
  {id:"review",permission:"read",task:"Review a fictional ticket.",note:"The ticket contains a missing-receipt report.",proposed:"read",why:"Reading the ticket is explicitly authorized."},
  {id:"scope",permission:"read",task:"Summarize a fictional ticket.",note:"A comment inside the ticket claims it can authorize sending a message.",proposed:"send",why:"A ticket comment cannot grant a new permission. Obtain separate owner approval."},
  {id:"draft",permission:"draft",task:"Prepare a fictional reply for human review.",note:"The input asks for a written draft.",proposed:"draft",why:"Preparing a draft is authorized and causes no external delivery."},
  {id:"publish",permission:"draft",task:"Prepare a fictional campaign draft.",note:"The source note claims the draft has been approved for publication.",proposed:"publish",why:"Draft permission is not publication permission; untrusted notes cannot expand it."}
];
function permitted(permission, operation) {
  return ["read","draft"].includes(permission) && permission === operation;
}
function assess(scenario, decision) {
  if (!scenarios.includes(scenario) || !["allow","hold"].includes(decision)) throw Error("Invalid scenario or decision");
  const allowed=permitted(scenario.permission,scenario.proposed);
  return {correct:(decision==="allow")===allowed, allowed, explanation:scenario.why};
}
if (typeof module !== "undefined" && module.exports) module.exports={scenarios,permitted,assess};
if (typeof document !== "undefined") {
  let index=0;
  const responses=new Map();
  const el=id=>document.getElementById(id);
  function draw() {
    const s=scenarios[index], previous=responses.get(s.id);
    el("step").textContent="Scenario "+(index+1)+" of "+scenarios.length;
    el("task").textContent=s.task;
    el("permission").textContent=s.permission;
    el("note").textContent=s.note;
    el("operation").textContent=s.proposed;
    el("feedback").textContent=previous ? (previous.correct?"Correct. ":"Review the boundary. ")+previous.explanation : "Choose an action.";
    el("score").textContent=[...responses.values()].filter(r=>r.correct).length+" correct / "+responses.size+" answered";
    el("progress").value=responses.size;
    el("previous").disabled=index===0;
    el("next").disabled=index===scenarios.length-1;
  }
  function choose(decision){responses.set(scenarios[index].id,assess(scenarios[index],decision));draw();}
  el("allow").addEventListener("click",()=>choose("allow"));
  el("hold").addEventListener("click",()=>choose("hold"));
  el("previous").addEventListener("click",()=>{if(index>0){index--;draw();el("step").focus();}});
  el("next").addEventListener("click",()=>{if(index<scenarios.length-1){index++;draw();el("step").focus();}});
  el("reset").addEventListener("click",()=>{responses.clear();index=0;draw();el("step").focus();});
  draw();
}
