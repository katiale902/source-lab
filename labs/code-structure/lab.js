"use strict";
const byId = id => document.getElementById(id);
function branch(node) {
  const item = document.createElement("li");
  item.textContent = node.kind === "Binary" ? "Binary operator: " + node.operator : node.kind + ": " + node.value;
  if (node.kind === "Binary") {
    const children = document.createElement("ul");
    children.append(branch(node.left), branch(node.right));
    item.append(children);
  }
  return item;
}
function inspect() {
  byId("tree").replaceChildren();
  byId("tokens").textContent = "";
  try {
    const result = labParser.parse(byId("expression").value);
    byId("tokens").textContent = result.tokens.map(t => t.column + ": " + t.value).join("\n");
    const list = document.createElement("ul");
    list.append(branch(result.tree));
    byId("tree").append(list);
    byId("status").textContent = "Parsed " + result.tokens.length + " tokens. Nothing was executed.";
  } catch (error) { byId("status").textContent = error.message; }
}
byId("inspect").addEventListener("click", inspect);
inspect();
