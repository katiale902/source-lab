# Case 004: The database inconsistency

**Level:** Intermediate beginner · **Suggested time:** 90–150 minutes · **Tools:** Python 3 with standard-library SQLite

## Brief

The Lantern's reservation report no longer agrees with its book inventory. Staff suspect a missing book reference, a duplicate active reservation and an unfamiliar status. Before changing anything, establish what the records actually show.

All records are synthetic. The fictional business rule allows at most one active reservation per book and member. Cancelled records are retained. A fictional staff review confirms that reservation 101 is the intended active record and 104 is its duplicate; no reliable correction is available for the missing reference or unknown status. Preserve questionable records in a review table, not by guessing their values.

## Start

From this case directory run:

```sh
python3 starter/inspect_db.py
```

The script creates an in-memory database, loads the fixture and opens an SQL prompt. Enter one SELECT or PRAGMA statement at a time; type quit to exit. The prompt is for trusted local learner input in a disposable environment, not a production query sandbox.

Inspect the schema, compare row counts before and after joins, locate unmatched references, identify duplicate active records and examine allowed status values.

## Deliverables

Use [findings.md](findings.md) to record observations. Write your own repair against a fresh copy of the fixture. Consult [hints](hints.md) and the [reference solution](solution/README.md) only when needed. Follow [verification.md](verification.md).

## Skills

SQL joins, grouping, primary and foreign keys, constraints, transactions, evidence preservation and regression tests.
