# Week 02 — HTML: The editorial article

Time: 3 hours (including 30 minutes for outstanding Week 01 notes if needed). No CSS or JavaScript required. This is the sequential HTML lesson, distinct from the existing cross-topic Lab 02 Reading the evidence.

## Objective
Build and explain a semantic article with a heading hierarchy, image, internal link and list. Use a free text editor, browser and GitHub. Download index.html and city.svg together and open index.html locally. GitHub displays source, not a running page.

## Structure
```mermaid
flowchart TD
 B[body] --> H[header]
 B --> M[main]
 B --> F[footer]
 M --> A[article]
 A --> T[h1 and introduction]
 A --> I[figure and image]
 A --> N[nav and link]
 A --> S[section and h2]
```

![Original city illustration](city.svg)

HTML is the meaning and structure of a page, like a magazine manuscript before art direction. An element is a tag and its content (some elements, such as img, have no closing tag). An attribute adds information to a tag. Nesting means putting one element inside another.

## Read the specimen
- doctype requests standards mode; html lang identifies the language.
- head contains metadata; charset sets UTF-8, viewport supports mobile sizing, title names the browser tab.
- body contains visible page content. header introduces the publication; main contains its main content; article is a self-contained story.
- h1 is the main heading; h2 introduces a subsection; p is a paragraph.
- figure groups an image and caption. img src names the local file; alt describes the meaningful image; width and height set its dimensions.
- nav groups navigation links; aria-label names this navigation region. a href="#details" points to the matching id on section.
- ul groups unordered items; li represents each item. footer closes the page.

## Experiments
Make a copy of index.html called my-article.html beside city.svg. Open it in a browser. Predict, change one thing, save, reload, observe, explain.
1. Change the h1 words. The article headline changes, but the tab title does not.
2. Change h1 to h2 temporarily (both tags). Default appearance usually becomes smaller, but the semantic hierarchy also changes. Restore h1.
3. Change href="#details" to href="#missing". Click the link; the fragment changes but no matching section is found. Restore the correct target. On a short page there may be no visible scroll even when correct; check the URL and matching ID.
4. Change img src to missing.svg. The image fails to load; alternative text may appear. Restore the correct path.
5. Add one li and personalize the article. Keep one main h1 and a logical heading order.

## Deliverable
Commit my-article.html and your own notes.md with predictions, observed outcomes and repairs. Do not claim a result you have not observed. No personal data or secrets.

## Completion
- [ ] Article opens locally and image loads.
- [ ] Main heading, subsection, paragraph, list and matching internal link are present.
- [ ] Meaningful alt text and document language are present.
- [ ] Four experiments documented, intentional errors restored.
- [ ] Personalized article and notes committed.

## Knowledge check
What is an attribute? Why is h1 not merely a font size? What connects href to id? What does alt do? Why is title different from h1?

## References
- [MDN: Basic HTML syntax](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Basic_HTML_syntax)
- [MDN: HTML elements](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements)
- [W3C: Images tutorial](https://www.w3.org/WAI/tutorials/images/)
- [W3C HTML checker](https://validator.w3.org/nu/)

Next: CSS typography and cinematic editorial styling. The starter is intentionally unstyled; no browser test is claimed.
