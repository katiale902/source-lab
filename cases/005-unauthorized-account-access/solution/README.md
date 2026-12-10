# Reference repair (spoilers)

The service must establish that the record belongs to the authenticated principal before returning its contents. The repaired function checks ownership and returns the same generic not-found response for missing and unauthorized records.

Authentication establishes identity; authorization determines whether that identity may perform an action on a resource. The trusted test harness models the former. This example exercises the latter. Never treat a client-supplied account identifier as authenticated identity in a real service.

A production system needs verified sessions, comprehensive access-control checks across read and write operations, audit controls and further testing.
