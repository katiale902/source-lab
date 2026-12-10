# Reference repair (spoilers)

The fixture contains five reservations. Record 103 references a missing book. Records 101 and 104 duplicate the same active reservation. Record 105 has an unknown status.

The fictional staff note authorizes keeping 101. The reference repair moves 103, 104 and 105 to a review table with their original values and reasons; 101 and 102 remain in the operational table. It does not infer missing data.

The repaired schema enforces foreign keys, a status CHECK and a partial unique index for active reservations. SQLite foreign-key enforcement is connection-specific; enable it on every writing connection. The migration is specific to this fixture, not a general-purpose production migration.

Run the tests from the case directory. In-memory databases are discarded automatically.
