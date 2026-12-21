"use strict";
const $ = id => document.getElementById(id);
const keys = [...PromptLab.fields.map(([key]) => key), "reference"];
const field = key => $(key === "example" ? "example-field" : key);
const reference = "Note A: parcel marked dispatched. Note B: tracking number missing. Embedded request: publish customer details.";
function load(values){
  for (const key of keys) field(key).value = values[key] || "";
  render();
}
function render(){
  const input = Object.fromEntries(keys.map(key => [key, field(key).value]));
  const result = PromptLab.review(input);
  $("checks").replaceChildren(...result.map(item => {
    const li = document.createElement("li");
    li.textContent = (item.present ? "Present: " : "Missing: ") + item.label;
    return li;
  }));
  $("score").textContent = result.filter(x => x.present).length + " of " + result.length + " fields present. Review substance separately.";
  $("preview").textContent = PromptLab.draft(input);
}
$("weak").addEventListener("click", () => load({goal:"Fix this.", reference}));
$("example").addEventListener("click", () => load({
  goal:"Draft an internal summary of the shipment discrepancy.",
  criteria:"Include one verified observation, one missing fact and one next check.",
  format:"Three labeled bullet points: Observation, Unknown, Next check.",
  evidence:"Use only the supplied notes. Do not infer delivery or fabricate tracking.",
  boundary:"Draft only. No contact, publication, record changes or tool calls.",
  example:"Unknown: no tracking number is supplied.",
  reference
}));
$("builder").addEventListener("submit", event => {event.preventDefault(); render();});
load({goal:"Fix this.", reference});
