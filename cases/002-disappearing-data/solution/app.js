(() => {
  "use strict";
  const KEY = "source-lab.case002.solution.v1";
  const form = document.getElementById("entry-form");
  const input = document.getElementById("title");
  const list = document.getElementById("entries");
  const status = document.getElementById("status");
  let entries = [];
  let writable = true;

  function load() {
    try {
      const raw = localStorage.getItem(KEY);
      if (raw === null) return [];
      const parsed = JSON.parse(raw);
      if (!Array.isArray(parsed) || !parsed.every(item => typeof item === "string" && item.trim().length > 0 && item.length <= 120)) {
        throw new Error("Invalid saved data");
      }
      return parsed;
    } catch {
      writable = false;
      status.textContent = "Saved data could not be read. Changes will not overwrite it.";
      return [];
    }
  }

  function save(next) {
    if (!writable) return false;
    try {
      localStorage.setItem(KEY, JSON.stringify(next));
      return true;
    } catch {
      status.textContent = "Could not save. Your previous list is unchanged.";
      return false;
    }
  }

  function render() {
    list.replaceChildren();
    entries.forEach((title, index) => {
      const li = document.createElement("li");
      const label = document.createElement("span");
      label.textContent = title;
      const remove = document.createElement("button");
      remove.type = "button";
      remove.textContent = "Remove";
      remove.setAttribute("aria-label", "Remove " + title);
      remove.addEventListener("click", () => {
        const next = entries.filter((_, i) => i !== index);
        if (!save(next)) return;
        entries = next;
        render();
        status.textContent = "Book removed.";
      });
      li.append(label, remove);
      list.append(li);
    });
  }

  entries = load();
  render();
  form.addEventListener("submit", event => {
    event.preventDefault();
    const title = input.value.trim();
    if (!title || title.length > 120) {
      status.textContent = "Enter a title between 1 and 120 characters.";
      return;
    }
    const next = [...entries, title];
    if (!save(next)) return;
    entries = next;
    render();
    form.reset();
    status.textContent = "Book saved.";
  });
})();
