# Practice sequence

## Guided

**Queue tasks** · `pending = 6`

A worker processes jobs from a waiting list called a queue.

**Interrupt a write** · `insert → stop → rollback`

A transaction groups changes so an interruption before commit leaves no partial result.

**Restart and repeat** · `6 tasks → 6 distinct results`

A unique task number makes redelivery safe. Compare titles and counts after a second run.

## Independent

Predict the committed and pending counts after interruption. Compare your prediction with the printed observations. Stop if a committed result disappears.

## Advanced

Consider an email sent before commit. A rollback cannot recall it. Design a recipient that remembers previously processed task numbers.
