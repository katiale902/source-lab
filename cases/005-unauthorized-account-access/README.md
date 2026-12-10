# Case 005: The unauthorized account access

**Level:** Intermediate beginner · **Suggested time:** 60–90 minutes · **Tools:** Python 3.10 or later

## Brief

The Lantern reading room keeps separate reservation records for its fictional members. A regression report suggests that an account isolation rule is missing. Review the local service function, establish the expected behavior and repair the authorization check.

This case is deliberately offline: no web server, network requests, real credentials or accounts. The Principal object is supplied by a trusted test harness to represent an identity already authenticated elsewhere. Authentication itself is outside the scope of the example.

## Start

From this case directory:

```sh
python3 -m unittest discover -s starter -v
```

Some tests should fail in the intentionally broken starter. Read the tests and explain the expected behavior before editing. The same test suite is included alongside the reference implementation.

## Deliverables

- Record the failing test names and the relevant source condition.
- Explain authentication versus authorization.
- Repair the local function so each principal can access only its own records.
- Confirm legitimate access still works, and missing and unauthorized records return the same generic response.
- Record your evidence, repair and retest in [findings.md](findings.md).

Use [hints](hints.md) when stuck and [verification.md](verification.md) to check your repair. The [reference solution](solution/README.md) contains spoilers.

Only use the provided fictional fixtures. Do not apply the exercise to third-party systems.
