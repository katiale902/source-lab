# Week 04 — Responsive layouts: The Quiet City magazine

Budget: 4 hours including documentation. Week 03 notes.md was not found; review CSS for 30 minutes. Starter availability is not learner completion.

## Objective
Build one magazine page that reflows from one to two to three columns. Responsive design adapts to available space. A viewport is the browser's visible area; a breakpoint is a threshold for changing styles. Flexbox arranges items along an axis; Grid arranges rows and columns. A fluid width changes with available space; a fixed width does not.

## Visual model (illustrative, not screenshots)
```mermaid
flowchart TD
 A[Viewport width] --> B{At least 64rem?}
 B -->|Yes| C[Three columns]
 B -->|No| D{At least 40rem?}
 D -->|Yes| E[Two columns]
 D -->|No| F[One column]
```
Phone: [A] / [B] / [C]. Tablet: [A][B] / [C]. Desktop: [A][B][C]. Same HTML, different CSS.

## Tools and steps
Use a free browser, text editor, DevTools responsive mode and GitHub. Download index.html and styles.css into the same folder; open index.html locally. No dependencies. GitHub's file viewer does not execute HTML. Copy files for your experiments.

The viewport meta tag tells mobile browsers to use device-width CSS viewport and initial zoom. box-sizing: border-box includes padding and border in declared width. width: 100% fills available space; max-width: 72rem caps it; margin: 0 auto centers the wrapper. Flexbox lays out navigation; flex-wrap permits another row; justify-content distributes remaining space. Grid creates the story layout; gap separates tracks. minmax(0, 1fr) allows a track to shrink and take one share of free space; repeat creates equal tracks. min-width: 0 allows cards to shrink; overflow-wrap handles long words. SVG width: 100% and height: auto preserve proportions. Media queries apply rules only when their condition matches; later matching grid declarations override the base rule. rem is a relative unit; in media queries it uses the initial font size.

## Controlled experiments
Predict, edit one value, save, reload, observe and explain. Restore each before the next.
1. Resize to 320, 768 and 1280 CSS px. Expected 1, 2, 3 columns with default 16px initial font size.
2. Change first breakpoint 40rem to 50rem; at 768px expect one rather than two columns.
3. Change gap 1rem to 2rem; expect wider gutters and narrower cards.
4. Change flex-wrap: wrap to nowrap in .masthead; narrow the viewport and observe whether items crowd or overflow.
5. Debug: temporarily replace main's fluid width by adding main { width: 900px; } at the end. At 320px expect horizontal overflow. Inspect main's computed width, remove the rule and verify the repair. Do not hide overflow as a substitute for fixing it.
6. Change one headline font size and check wrapping.

## Deliverable
Personalized magazine HTML/CSS and notes.md with predictions, actual observations, one repair and screenshots at three widths if available. Sample results above are predictions only. Check keyboard links and no horizontal page scrolling at 320 CSS px; check readable text at zoom. Preserve original starter.

## Time
30 min CSS review; 40 min theory; 50 min experiments; 60 min personalization; 30 min debugging; 30 min notes and commit = 4 hours.

## Completion
- [ ] Explain viewport, breakpoint, Grid and Flexbox.
- [ ] Observe one, two and three columns at the stated widths.
- [ ] Complete four controlled experiments and repair fixed-width bug.
- [ ] Verify links, reading order and no unintended horizontal scroll.
- [ ] Commit personal files and notes.

## Knowledge check
1. Why is a fixed 900px width problematic on a phone?
2. What does min-width in a media query mean?
3. Which layout tool suits rows and columns?
4. What is the difference between gap and padding?
5. Why keep the viewport meta tag?

## References
- [MDN Responsive design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design)
- [MDN Media queries](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Media_queries)
- [MDN Grid](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Grids)
- [MDN Flexbox](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Flexbox)
- [W3C Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)

Prepared December 27, 2026. Browser execution not verified. No hosting changes.
