# Chaos engineering and resilience testing

Chaos engineering tests a prediction by causing a small, controlled failure. We expect every queued task to leave exactly one saved result after a worker stops.

**Queue tasks** · `pending = 6`

A worker processes jobs from a waiting list called a queue.

**Interrupt a write** · `insert → stop → rollback`

A transaction groups changes so an interruption before commit leaves no partial result.

**Restart and repeat** · `6 tasks → 6 distinct results`

A unique task number makes redelivery safe. Compare titles and counts after a second run.

## Interview questions

What does a worker consume?

Why try the same jobs twice?
