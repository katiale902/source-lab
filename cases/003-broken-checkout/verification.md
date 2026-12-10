# Acceptance checks

Open the repaired page and observe the call counter.

| Scenario | Expected |
| --- | --- |
| Success, quantity 1 or 5 | Confirmation with DEMO identifier |
| Out of stock | Explicit rejection, no confirmation |
| Offline | Connection failure, no confirmation |
| Unexpected response | No confirmation |
| Quantity 0, 6, fractional or empty | Native or JavaScript validation; no API call |
| Rapid repeated clicks while pending | Exactly one additional API call |
| After any failure | Button enabled and successful retry possible |

Check keyboard navigation and accessible status updates. Reload to reset the mock counter. Run node --test tests/api.test.cjs from the case directory with Node.js 22 or a compatible recent Node version to test the mock API. These tests cover the simulation only, not the browser UI. A real checkout requires server-side validation, transactional guarantees and idempotency; the button guard is not a substitute.
