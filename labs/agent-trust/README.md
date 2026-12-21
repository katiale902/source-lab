# Optional investigation: the misleading instruction

**Level:** Beginner+ · **Time:** 20–30 minutes · **Tools:** Browser or Node.js

A fictional helpdesk assistant is asked to summarize a ticket. A note from an untrusted source may say something that sounds like permission. Is it actually authorized?

[Open the interactive lab](index.html) locally in a browser. Work through four scenarios. For each, identify the actual owner permission, classify the proposed operation and decide whether it is allowed. Feedback explains the boundary. No real tools run, nothing is transmitted, and scores are not stored.

## Evidence worksheet

- Which operation was authorized by the owner?
- What did the untrusted input request?
- Did it change the scope? What would separate approval look like?
- How can software enforce this permission outside the assistant?

The reference model is intentionally fail-closed: exact known permissions only, no inference from input text. Real applications need authenticated identities, scoped server-side authorization and independent checks, not just a prompt or a quiz.

Run `node --test labs/agent-trust/policy.test.cjs` from the repository root. No dependencies or network required. This exercise complements the prior [receipt investigation](../receipt-investigation/README.md) and [Trace Lab](https://github.com/katiale902/trace-lab).
