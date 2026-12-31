# Source Lab

**Learn to code like a detective.**

A website breaks. Data disappears. A request returns something nobody expected. Where do you start?

Source Lab is an open-source learning project about understanding software by investigating it. Instead of following a recipe to build another application, the idea is to read unfamiliar code, examine the evidence, form a hypothesis and find out what actually happened.

No previous programming experience is required for the introductory labs. Later investigations will build on those foundations.

**Want to help?** [Try the first two labs as a beginner](https://github.com/katiale902/source-lab/issues/22). Tell us where the instructions made sense, where you got stuck, and what helped you solve the mystery.

[More projects by Katia](https://github.com/katiale902)

## Open the first file

[**Lab 01: How the web works**](01-web-fundamentals/01-how-the-web-works/README.md)

Follow a browser request through the network, inspect the response and explain how a webpage reaches your screen.

- [Investigation notes](01-web-fundamentals/01-how-the-web-works/lab-notes.md)
- [HTML and CSS playground](01-web-fundamentals/01-how-the-web-works/playground.html) (download and open in a browser)

Then [**Lab 02: Reading the evidence**](01-web-fundamentals/02-reading-the-evidence/README.md). Break a small working page in four ways and learn what each failure looks like: a link to a missing ID, a fixed width on a phone, a `null` error in the Console and a toggle's changing attributes. These are the skills Case 001 relies on.

Two introductory labs and five investigations are written, and the five investigations are verified. Start with the foundation or choose a case below.

## Case files

| Case | Scenario | What you investigate | Status |
| --- | --- | --- | --- |
| Lab 01 | How the web works | DNS, HTTP, HTML and browser developer tools | Available |
| Lab 02 | Reading the evidence | Link targets, widths and overflow, Console errors, attributes | Available |
| 001 | [The abandoned website](cases/001-abandoned-website/README.md) | Broken navigation, CSS, responsive layouts and DOM debugging | Available · verified |
| 002 | [The disappearing data](cases/002-disappearing-data/README.md) | JavaScript, state, persistence and data recovery | Available · verified |
| 003 | [The broken checkout](cases/003-broken-checkout/README.md) | Simulated API responses, asynchronous JavaScript, validation and error handling | Available · verified |
| 004 | [The database inconsistency](cases/004-database-inconsistency/README.md) | SQL joins, constraints, evidence preservation and data integrity | Available · verified |
| 005 | [The unauthorized account access](cases/005-unauthorized-account-access/README.md) | Python service logic, authorization and account isolation tests | Available · verified |

## Optional lab: prompt investigation

[Practice writing testable AI assignments](labs/prompt-design/README.md) with a local interactive builder, synthetic evidence, explicit boundaries and a structure checklist. No model or API is invoked; the checklist is not a safety or quality score.

## Optional lab: responsive prototypes

[Build and investigate a lightweight prototype](labs/responsive-prototype/README.md) using fluid CSS Grid, local HTML sections and allowlisted fragment navigation. No dependencies, remote partials or real personal data.

## Optional lab: compiler diagnostics and type checking

[Catch the bug before execution](labs/compiler-diagnostics/README.md) explores syntax trees, pure type inference and precise error messages with a fictional, non-executing expression checker. No Elm or Haskell installation is needed.

## How the investigations will work

Each case is designed to stand on its own, with a fictional brief, starter files, observations, optional hints and a way to verify the result. The objective is not simply to make the error disappear. It is to understand why it occurred.

1. Read the brief and reproduce the problem.
2. Inspect the source, logs or other supplied evidence.
3. Write down a hypothesis and test it.
4. Make the smallest justified repair and verify the outcome.
5. Document the findings, including anything still uncertain.

Start with browser tools and plain HTML, CSS and JavaScript. Introduce frameworks and backend tools when the problem calls for them. The longer-term path includes React, Node.js, SQL, Next.js, accessibility, testing and secure full-stack development.

## Work on a case

Fork or clone the repository, open the available lab and keep your own notes as you go.

```sh
git clone https://github.com/katiale902/source-lab.git
cd source-lab
```

The introductory exercise needs a desktop browser with developer tools. Its optional playground can be opened locally without a build step. Future cases may have their own setup requirements.

Use fictional data and controlled environments. Never investigate systems without authorization or publish credentials, personal information or raw sensitive network captures.

## Two sides of the same problem

| Project | Focus |
| --- | --- |
| **Source Lab** | Read, understand, debug and repair software. |
| [**Trace Lab**](https://github.com/katiale902/trace-lab) | Digital investigations, evidence integrity and defensive security. |

One explores how systems work. The other explores what they leave behind when something goes wrong.

## Contribute

Have an interesting bug, a confusing piece of code or an idea for a small investigation? Open an issue or send a pull request. Fictional scenarios, reproducible failures, clear explanations and thoughtful hints are especially welcome.

## References

[MDN Web Docs](https://developer.mozilla.org/) · [W3C](https://www.w3.org/) · [React](https://react.dev/) · [OWASP](https://owasp.org/)

## License

[MIT](LICENSE)

## Local verification

Install Python 3.12 or newer and Node.js 22, then run `python3 verify.py` from the repository root (or `python verify.py` on Windows). The runner checks dashboard syntax and the reference tests for cases 003–005. No GitHub Actions or hosted runners are required.

For the browser cases, `python3 tools/browser_checks.py` automates the checks in each case's `verification.md`. It confirms that every reference solution passes and that every starter is still broken in the way its brief describes. It needs Playwright, installed once with `python3 -m pip install playwright && python3 -m playwright install chromium`.

Both runners passed on 10 December 2026. See [VERIFICATION.md](VERIFICATION.md) for the results and what was not covered.

### Case desk notebook recovery (review branch)

The dashboard validates saved notebook containers, accepts only known case IDs, bounds note lengths and hint counts, and preserves unreadable storage instead of overwriting it. In recovery mode edits are temporary; export the original `source-lab-v1` value in browser developer tools before resetting that key. This is local browser storage, not encrypted or synchronized. Implementation is proposed in this branch; browser verification and deployment are not yet confirmed. The December 10 verification report refers to the earlier case exercises, not this change.

Optional notebook regression checks: after installing Playwright and Chromium as above, run `python3 tools/notebook_checks.py`. The proposed suite uses synthetic notes and disposable browser contexts to check persistence, case separation, malformed snapshot preservation, separate profile isolation, exact hint restoration, and storage read/write failure. It has not yet been executed; it does not establish sandboxing of arbitrary learner code.

## Optional investigation: support-desk isolation
[Support queue exercise](labs/support-desk/README.md) teaches project-scoped identifiers, stale updates and permitted state transitions using entirely fictional records. Run the tests locally.

## Design standard

See [DESIGN.md](DESIGN.md) for the project-specific visual contract and [portfolio UI/UX workflow](.agents/skills/portfolio-ui-ux/SKILL.md) for interface changes and review.
## Optional investigation: the missing receipt

[Follow the request evidence](labs/receipt-investigation/README.md) to correlate fictional software logs, identify a recorded error, and distinguish it from evidence of denied access. No live system or personal data is involved. Run the local reference tests in the lab directory.

## Optional investigation: the misleading instruction

[Open the interactive trust-boundary lab](labs/agent-trust/index.html) or [read the exercise](labs/agent-trust/README.md). Four fictional scenarios help distinguish an authorized operation from instructions in untrusted data. No actual actions, accounts or network calls. The main local verifier now includes this lab and the receipt investigation.

## Optional investigation: code structure
[Open the expression explorer](labs/code-structure/index.html) to inspect tokens, syntax trees, precedence and diagnostics without executing input. Six regression checks cover the bounded grammar; browser review remains pending.
