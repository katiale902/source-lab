# Verify the repair

Open your repaired index.html, reload and inspect the Console. Run these checks manually and record the actual result.

| Check | Expected |
| --- | --- |
| Select Contact | URL fragment is #contact and the section is the target |
| Select Events | URL fragment is #events |
| Responsive mode at 320, 375, 768 and 1024 CSS pixels | No horizontal page overflow; content remains readable |
| Opening hours before clicking | Hidden; aria-expanded is false |
| First click | Visible; aria-expanded is true; label says Hide opening hours |
| Second click | Hidden; aria-expanded is false; label says Show opening hours |
| Tab and activate controls | Visible focus and normal keyboard operation |
| Console | No uncaught errors |

For a numeric overflow check, enter this read-only expression in DevTools:

```js
document.documentElement.scrollWidth <= document.documentElement.clientWidth
```

This should return true at each test width. It does not replace a visual review.

For the toggle, inspect the button and paragraph in Elements after each click. Compare aria-expanded and the hidden attribute.

These are manual acceptance checks, not a claim that browsers have been tested.
