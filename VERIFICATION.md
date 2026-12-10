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

## Not covered

- A visual review of layouts beyond the overflow measurement.
- Screen readers, and keyboard use beyond pressing Enter on the toggle.
- Safari and Firefox. Only Chromium was used.
- Storage denial and quota failures in case 002.
- The introductory lab and its playground, which have no pass/fail checks.
