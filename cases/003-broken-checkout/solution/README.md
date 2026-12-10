# Reference repair (spoilers)

Check response.ok before interpreting the payload. Validate reservationId before confirming success. Report a rejected Promise as an unconfirmed reservation. Guard pending submissions and disable the button, restoring both in finally.

The simulation is deliberately limited: it is not a real reservation service. A production backend must enforce authorization, quantity and stock rules, concurrency protection and idempotency independently of the browser. Follow the manual acceptance checks.
