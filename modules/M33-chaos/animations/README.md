# Chaos engineering and resilience testing simulation

Step through [the offline animation](../slides.html) with the arrow keys. Predict the outcome before the final step.

**Queue tasks** · `pending = 6`

A worker processes jobs from a waiting list called a queue.

**Interrupt a write** · `insert → stop → rollback`

A transaction groups changes so an interruption before commit leaves no partial result.

**Restart and repeat** · `6 tasks → 6 distinct results`

A unique task number makes redelivery safe. Compare titles and counts after a second run.
