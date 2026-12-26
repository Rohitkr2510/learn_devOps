# Practice sequence

## Guided

**Write** · `POST /tasks`

The proxy forwards a new task to the application.

**Recreate** · `docker compose down`

The ordinary shutdown preserves named volumes. Recreate both services.

**Prove** · `GET /tasks`

Compare the exact record through the proxy before the lab removes its private resources.

## Independent

Recreate the stack and recover the original task. Where should the database live?

1. Container writable layer
2. Named volume mounted at the data folder
3. Process memory

## Advanced

Recreate only the proxy and predict what happens to the rows.
