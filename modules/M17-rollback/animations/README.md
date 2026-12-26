# Continuous delivery and rollback simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Baseline** · `POST /tasks`

Record the newly created task number and title in PostgreSQL.

**Detect** · `GET /tasks → 503`

A status of 503 means the task list is unavailable even though the health endpoint responds.

**Recover** · `GET /tasks → 200`

After changing only the application version, compare the response against the original record.
