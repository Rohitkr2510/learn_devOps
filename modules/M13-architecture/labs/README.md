# Practice sequence

## Guided

**Create** · `POST /tasks`

Submit a title and keep the returned task number.

**Restart** · `stop → start`

Process memory disappears when the worker exits.

**Read** · `GET /tasks`

Compare the exact row with the saved response.

## Independent

Two app processes run in sequence. Where should both look for the same task?

1. Separate temporary files
2. In-memory lists
3. One shared database file

## Advanced

Create two tasks with the same title and check their numbers after restart.
