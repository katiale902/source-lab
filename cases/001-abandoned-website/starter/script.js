const button = document.querySelector(".opening-button");
const hours = document.getElementById("opening-hours");
button.addEventListener("click", () => {
  const expanded = button.getAttribute("aria-expanded") === "true";
  button.setAttribute("aria-expanded", String(!expanded));
  hours.hidden = expanded;
  button.textContent = expanded ? "Show opening hours" : "Hide opening hours";
});
