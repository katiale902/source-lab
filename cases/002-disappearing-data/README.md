# Case 002: The disappearing data

**Level:** Beginner+ · **Suggested time:** 90–150 minutes · **Tools:** Browser, text editor, optional Python local server

## Brief

The Lantern reading room has a new reading list. Staff say books sometimes vanish after a refresh, removed books return, and damaged saved data is silently replaced. Investigate these reports using browser storage and JavaScript. The site is fictional and runs locally.

## Start

From the repository root run:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/cases/002-disappearing-data/starter/ in a browser. Use a fresh browser profile if possible. The case uses a dedicated localStorage key; do not clear storage for unrelated sites.

Open DevTools and inspect Application/Storage and Console. Add two fictional books, reload, remove one, and reload again. Inspect which key is actually written and which is read. Fix the first defect before retesting the removal report. The corrupted-data test comes last.

## Deliverables

Record evidence and hypotheses in [findings.md](findings.md). Use [hints](hints.md) only as needed. Follow [verification.md](verification.md) and compare with the [reference solution](solution/README.md) after your attempt.

All data must be fictional. Do not use private reading histories or other personal information. The browser storage is not encrypted.
