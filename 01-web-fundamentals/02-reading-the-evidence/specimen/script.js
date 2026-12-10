// Finds the button by its class, then shows or hides the notes paragraph.
const toggle = document.querySelector(".notes-toggle");
const notes = document.getElementById("notes-text");

toggle.addEventListener("click", () => {
  const isOpen = toggle.getAttribute("aria-expanded") === "true";
  toggle.setAttribute("aria-expanded", String(!isOpen));
  notes.hidden = isOpen;
  toggle.textContent = isOpen ? "Show staff notes" : "Hide staff notes";
});
