# Verification report

**Date:** 10 December 2026
**Environment:** Linux, Python 3.13, Node.js 22, headless Chromium (Playwright)

Each case was checked twice: the reference solution should pass, and the starter should fail in the ways its brief describes. A starter that accidentally works would leave students with nothing to investigate.

## Automated checks (`python3 verify.py`)

4 of 4 check groups passed.

| Check | Result |
| --- | --- |
| `dashboard.js` syntax | Pass |
| Case 003 mock API tests | 5/5 pass |
| Case 004 integrity tests against `solution/repair.sql` | 8/8 pass |
| Case 005 account isolation tests against `solution/` | 8/8 pass |
| Case 005 tests against `starter/` (bug present) | 4 of 8 fail, as intended |

## Browser checks (`python3 tools/browser_checks.py`)

These automate the tables in each case's `verification.md`.

| Case | Solution | Starter | Starter fails on |
| --- | --- | --- | --- |
| 001 The abandoned website | 11/11 | 4/11 | Contact link goes to `#contact-us`; horizontal overflow at 320, 375 and 768 px; opening-hours toggle throws `Cannot read properties of null`, so neither click nor Enter opens it |
| 002 The disappearing data | 9/9 | 3/9 | Saved titles vanish on reload; malformed or wrong-shape storage is silently overwritten with "Book saved." |
| 003 The broken checkout | 13/13 | 9/13 | Out of stock, offline and unexpected responses all say "Reservation confirmed"; 4 rapid clicks make 4 API calls |

Case 003's starter already validates quantity and re-enables the button, so those checks pass in both versions. That matches the brief, which lists only the four reports above.

## Case 004 starter evidence

Loading `starter/fixture.sql` in `starter/inspect_db.py` shows the three planted problems: reservation 103 points at a book that does not exist (`PRAGMA foreign_key_check` reports it), reservation 104 is a second active hold on book 1, and reservation 105 has the status `unknown`.

## Lab 02 specimen

Each experiment in Lab 02 was run in Chromium against `specimen/index.html` to confirm the lab describes what actually happens.

| Experiment | Observed |
| --- | --- |
| 1. Link target | Staff notes link scrolls to `#staff-notes`. With `href="#notes"` the address bar changes but the page does not move, and no element has that ID |
| 2. Overflow | Page fits at 320, 375 and 768 px. With `width: 700px` on `.shelf` it overflows at 320 and 375 px and still fits at 768 px |
| 3. Console | `.notes-toggle` returns the button, `.notes-button` returns `null`, and calling `addEventListener` on it throws `Cannot read properties of null (reading 'addEventListener')` |
| 4. Attributes | `hidden`, `aria-expanded` and the label change together on each click and on Enter |

The specimen and the Lab 01 playground load without errors and fit at 390 and 1280 px. The Firefox error wording was not checked.

## Not covered

- A visual review of layouts beyond the overflow measurement.
- Screen readers, and keyboard use beyond pressing Enter on the toggle.
- Safari and Firefox. Only Chromium was used.
- Storage denial and quota failures in case 002.
- The introductory lab and its playground, which have no pass/fail checks.
