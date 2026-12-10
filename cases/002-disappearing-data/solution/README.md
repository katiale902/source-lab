# Reference repair (spoilers)

- Read and write the same storage key.
- Persist the next array successfully before changing the displayed state.
- Distinguish missing data from invalid or unavailable data. Block writes after a failed load rather than silently overwriting the saved value.

The reference solution also validates the data shape and renders user input with textContent. It uses a distinct storage key from the starter. It is a teaching example, not a production storage or recovery system. Follow the verification checklist before treating any repair as confirmed.
