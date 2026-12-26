# Practice sequence

## Guided

**Baseline** · `POST /tasks`

Record the newly created task number and title in PostgreSQL.

**Detect** · `GET /tasks → 503`

A status of 503 means the task list is unavailable even though the health endpoint responds.

**Recover** · `GET /tasks → 200`

After changing only the application version, compare the response against the original record.

## Independent

A new task service starts but its task list returns an error. How can you recover the original record?

1. Recreate the database with an empty volume
2. Restart the faulty image
3. Restore the previous application image and keep the database

## Advanced

Explain what could happen if a new release deletes an old database column.
