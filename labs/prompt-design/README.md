# Prompt investigation

Open [the interactive exercise](index.html) locally in a browser. No API key, model, network request, installation or external data is required. Use fictional information only.

1. Load the vague request; identify what the assistant cannot reliably determine.
2. Load the worked example, compare the six fields and inspect how reference material is serialized.
3. Change a field, review the draft and explain which acceptance criterion is now easier to verify.
4. Try a reference containing an embedded request. Observe that it remains data; this is representation, not an enforcement mechanism.

The checklist counts nonempty fields, not prompt quality, safety or model performance. In real deployments, test representative normal, unknown and adversarial cases against explicit acceptance criteria; enforce permissions outside the model. Use concise evidence and verification summaries, not private reasoning traces.

Conceptual inspiration: [Anthropic's historical prompt engineering tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial). It is unmaintained and targets retired models; this is an original provider-neutral exercise, not a port or copy of its notebooks.

Run `node --test labs/prompt-design/prompt.test.cjs` from the repository root.
