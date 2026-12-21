# Optional investigation: the missing receipt

**Level:** Beginner+ · **Time:** 30–45 minutes · **Tools:** Python 3, text editor

The fictional Lantern reading room reports that checkout R-17 returned an error. A support note speculates about unauthorized access, but that is not evidence. This exercise separates a software failure from a security incident using only synthetic, local records.

Read [events.json](events.json). Each event has a request identifier, sequence number within that request, component and outcome. The records are deliberately interleaved and out of order. Do not use names, real account data, network captures, or external systems.

1. Write your hypothesis before reading the reference.
2. Group records by request ID and order by sequence. Identify the first observed error, not an inferred root cause.
3. Compare R-17 to R-18. What evidence supports a checkout failure? Is there evidence of denied access? Does absence of a denial establish that no incident occurred?
4. Use the reference analyzer (`python3 analyze.py`) and compare its output against your notes.
5. Recommend a minimal software check and note what evidence is missing. Avoid claiming a breach or naming a suspect.

## Verification

Run `python3 -m unittest discover -s . -p 'test_*.py' -v` from this lab directory. Tests check ordering, separation, missing fields and duplicate sequence rejection. The analyzer is deliberately limited: it reports the first recorded error and explicit denial separately. It does not decide whether a crime or breach occurred.

## Evidence worksheet

| Observation | Source record | Confidence/limitation |
|---|---|---|
| First recorded checkout error | | |
| Comparison request outcome | | |
| Authorization evidence | | |
| Next verification step | | |

This local lab takes inspiration from evidence-led software analysis ([REA](https://github.com/morluto/rea)) and [incident response references](https://github.com/meirwah/awesome-incident-response); no external code or tools are installed. For deeper forensic investigations see [Trace Lab](https://github.com/katiale902/trace-lab).
