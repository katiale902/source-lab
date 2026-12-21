# Lab: responsive prototype and fragment navigation

Open [index.html](index.html) in your browser (all assets are local). This fictional reading room uses CSS Grid, fluid sizing, accessible links, and a small route allowlist. No jQuery, external HTML, data storage, backend, or real contact details.

1. Resize to 320px, 768px, and 1280px. Inspect computed grid columns, overflow, and text size. Change the minimum card width in a scratch copy and explain what breaks.
2. Click Events, then Contact. Use Back and Forward. Reload on #events. Observe that the document does not fetch additional HTML, and the current navigation state and focused heading follow the fragment.
3. Edit the URL fragment to #unknown; observe the overview fallback. Explain why a fixed allowlist is preferable to treating the URL as an HTML path.
4. Disable JavaScript and reload: every section should remain readable, and links should scroll to their named sections. Enable keyboard navigation and reduced-motion preferences and repeat.
5. Run `node --test labs/responsive-prototype/prototype.test.cjs` from the repository root and explain what the mocked DOM tests do and do not prove. Actual layout, keyboard, and assistive-technology checks require a browser.

Inspired by the lightweight layout and reusable-page concepts documented in Skeleton and Glue; this is an original implementation. Do not install or copy the obsolete Glue script.
