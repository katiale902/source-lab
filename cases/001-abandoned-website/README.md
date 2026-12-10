# Case 001: The abandoned website

**Level:** Beginner · **Time:** Suggested 60–120 minutes · **Tools:** Browser and text editor

## Brief

The Lantern, a fictional reading room, inherited a small website from a volunteer. Three things no longer work as expected. There is no framework, backend or external service to blame. Your task is to establish what is broken and make a minimal repair.

## Evidence

The fictional staff report says:

- Clicking Contact does not take visitors to the contact section.
- On a narrow phone screen, the event cards extend beyond the viewport.
- Clicking Show opening hours does nothing.

These are reports, not diagnoses. Reproduce each issue before changing the code.

## Start

Copy the [starter directory](starter/) to a working folder (or fork the repository). Open index.html in a desktop browser. Use the Elements, Console and responsive device tools. All assets are local; no installation is required.

Record your observations in [findings.md](findings.md). Change one thing at a time and repeat the same checks.

## Acceptance checks

- Contact navigation reaches the contact heading/section; Events still works.
- At 320px, 375px, 768px and desktop widths, there is no horizontal page overflow; cards remain readable.
- Opening hours start hidden, appear on the first click and hide on the second. Button text and aria-expanded match the visible state.
- The console shows no uncaught errors after reload and interaction.
- Links and button remain keyboard accessible.

Use [hints](hints.md) only if stuck. The [verification checklist](verification.md) explains how to check your work. The [reference solution](solution/) and its [explanation](solution/README.md) contain spoilers.

All people, organizations and events in this exercise are fictional. Do not collect real personal data.
