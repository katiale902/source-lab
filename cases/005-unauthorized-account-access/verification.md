# Verification

Run from this case directory:

```sh
python3 -m unittest discover -s starter -v
python3 -m unittest discover -s solution -v
```

The starter is intentionally broken before repairs. The reference is expected to pass eight tests; execution must be recorded separately. Check both directions of isolation, missing identity, unknown accounts, legitimate reads and generic denial responses.

These tests cover one local read function. They do not establish secure authentication, session handling, write authorization, concurrency safety or production readiness.
