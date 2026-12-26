# A durable Compose stack

Docker Compose starts related services together. An Nginx proxy forwards requests to the task application. A named volume gives the SQLite file a lifetime independent of its container.

**Write** · `POST /tasks`

The proxy forwards a new task to the application.

**Recreate** · `docker compose down`

The ordinary shutdown preserves named volumes. Recreate both services.

**Prove** · `GET /tasks`

Compare the exact record through the proxy before the lab removes its private resources.

## Interview practice

What connects services by name here?

Which shutdown would erase the practice data?

Removing volumes removes stored rows. Keep destructive cleanup separate from a restart drill.
