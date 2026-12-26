# A durable Compose stack simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Write** · `POST /tasks`

The proxy forwards a new task to the application.

**Recreate** · `docker compose down`

The ordinary shutdown preserves named volumes. Recreate both services.

**Prove** · `GET /tasks`

Compare the exact record through the proxy before the lab removes its private resources.
