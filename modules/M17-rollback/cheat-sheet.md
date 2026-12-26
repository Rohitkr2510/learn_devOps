# Continuous delivery and rollback

Continuous delivery (CD) keeps a tested release ready to deploy. A rollback returns traffic to a known working application version. Database contents have their own lifetime.

**Baseline** · `POST /tasks`

Record the newly created task number and title in PostgreSQL.

**Detect** · `GET /tasks → 503`

A status of 503 means the task list is unavailable even though the health endpoint responds.

**Recover** · `GET /tasks → 200`

After changing only the application version, compare the response against the original record.

## Interview practice

Which component holds the durable task?

Why check the original task after rollback?

A rollback repairs application behaviour. Data compatibility still matters. Check saved rows before declaring recovery.
