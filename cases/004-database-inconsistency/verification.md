# Verification

From the case directory:

```sh
python3 -m unittest discover -s tests -v
```

Expected: eight tests pass. Verify two valid operational records plus three preserved review records equal the five original records. Check that invalid references, statuses and duplicate active reservations are rejected, and cancelled history remains permitted.

The tests exercise the reference repair with a new in-memory database each time. They do not grade arbitrary learner repairs or demonstrate production migration safety. A real migration needs backups, review, rollback planning and concurrency testing.
