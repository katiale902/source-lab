# Acceptance checks

Use the local server and a dedicated browser profile. For the starter you are repairing, inspect the key source-lab.case002.starter.v1. The separate reference solution uses source-lab.case002.solution.v1, so testing it will not overwrite your work.

1. Start with no case-specific storage. Add two distinct fictional titles. Reload and check both remain.
2. Remove one, reload, and verify only the other remains.
3. Add the same title twice and remove one occurrence; exactly one should remain.
4. Submit whitespace only; no item should be created. Submit literal text such as <b>Test</b>; it should appear as text rather than markup.
5. In DevTools replace only the relevant case key with malformed JSON, for example a single opening bracket. Reload. Attempt to add a title. The original malformed value must remain unchanged and an understandable status must appear. Repeat with valid JSON of the wrong shape (an object instead of an array).
6. Restore the case key with a valid array or remove only that key to reset the exercise. Reload and check normal operation again.

Also check keyboard operation and console errors. These are manual checks, not a claim of completed browser testing. Storage denial and quota failure deserve separate browser tests.
