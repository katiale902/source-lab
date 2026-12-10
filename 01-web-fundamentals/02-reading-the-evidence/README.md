# Lab 02: Reading the evidence

**Level:** Absolute beginner | **Time:** 60–90 minutes | **Tools:** A desktop browser and its developer tools

## Objective

Learn to read the four kinds of evidence a webpage leaves behind: where a link points, how wide something is, what the Console says when a script fails, and how attributes change when you interact with the page.

In [Lab 01](../01-how-the-web-works/README.md) you watched a page arrive. Here you take one apart. You will open a small working page, break it on purpose in four ways and record what each break looks like. Once you recognise these signs in a page you broke yourself, you can spot them in one somebody else broke.

## The specimen

[`specimen/`](specimen/) holds the members' corner of The Lantern, the same fictional reading room used in the case files. It has a navigation bar, a reading list and a button that shows staff notes. Everything on it works.

Download or clone the repository, then open `specimen/index.html` in Chrome, Edge or Firefox. Open developer tools with F12, or right-click the page and choose **Inspect**. Firefox calls the Elements panel **Inspector**.

Nothing you change in developer tools is saved. Reload the page to undo every experiment.

## Experiment 1: Where does a link go?

1. Click **Staff notes** in the navigation. The page scrolls down, and the address bar now ends in `#staff-notes`.
2. Right-click the **Staff notes** link and choose **Inspect**. In Elements, find `href="#staff-notes"`.
3. Find the section it points to: `<section id="staff-notes">`. The text after `#` in a link must match an element's `id` exactly.
4. Break it. Double-click the `href` value in Elements and change it to `#notes`. Press Enter, scroll to the top and click the link again.

**Record:** What happened to the address bar? Did the page move? Does any element have `id="notes"`?

A link to a missing ID does not show an error anywhere. The address bar changes and the page simply stays where it is. Silent failures like this are why investigators check the evidence rather than waiting for an error message.

## Experiment 2: Why does something stick out?

1. Reload. Turn on the device toolbar (Ctrl+Shift+M, or Cmd+Shift+M on a Mac) and set the width to 320.
2. In the Console, type this expression and press Enter:

   ```js
   document.documentElement.scrollWidth <= document.documentElement.clientWidth
   ```

   `true` means the page fits the screen sideways. `false` means something is wider than the screen.
3. In Elements, select `<div class="shelf">`. Open the **Computed** tab and note its width.
4. Break it. In the **Styles** pane, click inside the `.shelf` rule, add `width: 700px` and press Enter. Run the Console expression again and scroll sideways.
5. Try widths 375 and 768 with the same rule.

**Record:** The shelf's computed width before and after, the Console result at each width, and the first width at which the page fits again.

A fixed width in pixels stays the same however narrow the screen gets. The original rule lets the grid share whatever space exists, which is why the specimen fits at every width before you change it.

## Experiment 3: What does the Console say?

1. Reload and open the **Console**. It should be empty. If it shows messages from a browser extension, ignore them for now.
2. Type `document.querySelector(".notes-toggle")` and press Enter. The Console shows the button, because a `.` selector finds an element by its class.
3. Type `document.querySelector(".notes-button")`. The Console shows `null`: nothing on the page has that class.
4. Break it. Type:

   ```js
   document.querySelector(".notes-button").addEventListener("click", () => {})
   ```

   In Chrome and Edge the error reads `Cannot read properties of null (reading 'addEventListener')`. Firefox words it differently, but it also mentions `null`.
5. Open `specimen/script.js` in a text editor and read its first line. Which class does it look for?

**Record:** The exact error text, and in your own words what `null` means here.

An error that mentions `null` usually means the code asked for an element that is not there. When a script fails like this on page load, the Console also shows the file name and line number. Click it to jump straight to the line.

## Experiment 4: How does the page change when you click?

1. Reload. In Elements, find the button `<button class="notes-toggle">` and the paragraph `<p id="notes-text" hidden>` below it.
2. Click **Show staff notes** on the page. Watch Elements: `aria-expanded` changes from `"false"` to `"true"`, and `hidden` disappears from the paragraph. The values flash briefly as they change.
3. Click again. Both go back.
4. Press Tab until the button has a visible outline, then press Enter. It works from the keyboard too.

**Record:** The values of `aria-expanded` and `hidden`, and the button label, after each click.

`hidden` controls whether the paragraph is shown. `aria-expanded` tells screen readers whether the content the button controls is open. A correct toggle keeps both in step with what is on screen.

## Deliverable and completion criteria

- [ ] Explain how a `#` link finds its target.
- [ ] Show the Console expression returning `true` before your change and `false` after it at 320 pixels.
- [ ] Record the `null` error and explain what caused it.
- [ ] Record the button's attributes before and after each click.
- [ ] Complete the [lab notes](lab-notes.md).

## Knowledge check

1. A link's `href` is `#events`. What must exist on the page for it to work?
2. Why can a `width: 700px` rule cause sideways scrolling on a phone but not on a laptop?
3. What does `document.querySelector` return when nothing matches?
4. What is the difference between `hidden` and `aria-expanded`?
5. Which failure in this lab produced no error message at all?

## Next

[Case 001: The abandoned website](../../cases/001-abandoned-website/README.md) is your first real investigation. You will not be told what is broken, only what staff reported. Everything you practised here applies.

## References

- [MDN: What are browser developer tools?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/What_are_browser_developer_tools)
- [MDN: Document.querySelector()](https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector)
- [MDN: aria-expanded](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-expanded)

[Return to Source Lab](../../README.md)
