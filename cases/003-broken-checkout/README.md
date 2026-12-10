# Case 003: The broken checkout

**Level:** Intermediate beginner · **Suggested time:** 90–150 minutes

## Brief

The Lantern has added a book reservation page. Staff report that unsuccessful reservations look successful and fast repeated clicks create duplicate requests. Inspect the evidence, not the assumptions.

The checkout is a simulation. It takes no payments, collects no personal data and sends no external network requests. Its mock API behaves like a small subset of fetch; HTTP status codes are simulated, not entries in the browser Network panel.

## Start

Open starter/index.html in a browser. Choose each response scenario, submit the form and observe the displayed message and call counter. Rapidly click Reserve during a pending request. Inspect app.js and api.js with DevTools or an editor.

Investigate four reports: a rejected request looks successful, an unexpected response looks successful, a connection failure looks successful, and repeated submissions are not blocked.

Record findings in [findings.md](findings.md). Work through [hints](hints.md) when needed and use [verification.md](verification.md) to check your repair. The [reference solution](solution/README.md) contains spoilers.

## What you practice

Promises, async/await, response status, payload validation, input validation, loading state and safe recovery after errors.
