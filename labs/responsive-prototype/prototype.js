"use strict";
// Navigation over existing DOM only. No HTML injection, fetch, arbitrary routes or storage.
function attachPrototype(doc, win){
 const links=[...doc.querySelectorAll('nav a[data-route]')];
 const panes=new Map([...doc.querySelectorAll('main section[data-pane]')].map(p=>[p.id,p]));
 const allowed=new Set(links.map(l=>l.dataset.route).filter(route=>panes.has(route)));
 if(!allowed.has("overview"))return;
 let current=null;
 function render(shouldFocus=false){
  const fragment=win.location.hash.slice(1);
  const route=allowed.has(fragment)?fragment:"overview";
  if(current===route)return;
  for(const [key,pane] of panes)pane.hidden=key!==route;
  for(const link of links){
   if(link.dataset.route===route)link.setAttribute("aria-current","page");
   else link.removeAttribute("aria-current");
  }
  current=route;
  if(shouldFocus){
   const heading=panes.get(route).querySelector("h2");
   if(heading){heading.setAttribute("tabindex","-1");heading.focus()}
  }
 }
 render();
 win.addEventListener("hashchange",()=>render(true));
}
if(typeof document!=="undefined"&&typeof window!=="undefined")attachPrototype(document,window);
if(typeof module!=="undefined"&&module.exports)module.exports={attachPrototype};
