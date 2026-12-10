# Reference repair (spoilers)

- Navigation: the Contact link used a fragment that did not match the contact section ID. Correct the link.
- Layout: a fixed 760px cards container overflowed small viewports. Use a fluid width and switch to one column on narrow screens.
- Opening hours: querySelector looked for a class absent from the markup, returning null. Use the class actually present. The existing toggle logic then has a valid button.

Open the solution index.html and follow the same verification checklist. Other repairs are valid if they satisfy the acceptance checks without unrelated changes.

This is a reference implementation; browser execution should still be verified.
