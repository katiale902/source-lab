# Week 03 — CSS: The quiet city, styled

Budget: 4 hours, including notes. Week 02 personal notes were not found; spend 30 minutes reviewing HTML first. This starter is not proof of learner completion.

## Objective
Style the previous article without changing its meaning. CSS is a stylesheet language. A selector matches elements; a declaration pairs a property and value. The cascade resolves competing declarations.

```css
h1 {
  font-family: Georgia, serif;
  font-size: 44px;
}
```

h1 selects the heading; font-family chooses a typeface with a fallback; font-size sets its size in CSS pixels. Braces contain declarations.

```mermaid
flowchart LR
 A[HTML structure] --> C[Browser rendering]
 B[CSS rules] --> C
```

Box model, outside to inside: margin → border → padding → content. Margin separates boxes; padding separates content from its border.

## Free tools and steps
Use a browser, plain text editor and GitHub. Download this folder and the sibling 02-html-fundamentals folder, preserving their relative locations. Open index.html. Compare it with the previous unstyled article. The link element loads styles.css. Copy this folder for your own experiments; preserve the starter.

Predict, edit one declaration, save, reload, observe, explain:
- Georgia, serif → Helvetica, Arial, sans-serif: headline character changes.
- 44px → 32px: headline becomes smaller.
- header/main/footer padding 24px → 8px: less internal spacing.
- body background #241e20 → #54252f: mood changes.
- Add h1 { color: #f0c6a2; } at the end: heading color changes.
- Temporarily change stylesheet href to missing.css: author styles disappear. Restore it.
- Add h1 { font-size: 30px; } at the end: later equal-specificity rule wins. Remove it afterward.

These are predicted results, not captured observations. Fonts vary by device. For a mobile experiment, use the existing [playground](../01-how-the-web-works/playground.html) or MDN's online playground. GitHub source viewer does not execute HTML.

## Deliverable
Personalized index.html and styles.css plus notes.md containing four predictions and actual results, one debugging observation and before/after screenshots if available. Keep links readable and keyboard focus visible. No frameworks, external fonts or secrets.

## Completion
- [ ] Explain selector, property, value, cascade, margin and padding.
- [ ] Load stylesheet and preserve semantic HTML.
- [ ] Complete four controlled experiments and repair broken stylesheet link.
- [ ] Verify image and internal link still work; check readability.
- [ ] Commit personal files and notes.

## Knowledge check
1. Which file controls appearance?
2. What does h1 select?
3. What differs between padding and margin?
4. Why does a later equal-specificity rule win in this example?
5. How would you diagnose a missing stylesheet?

## References
- [MDN CSS basics](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics)
- [MDN Getting started](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Getting_started)
- [MDN Box model](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model)
- [MDN Cascade](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Introduction)
- [W3C contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

Starter prepared December 20, 2026; browser execution not verified.
