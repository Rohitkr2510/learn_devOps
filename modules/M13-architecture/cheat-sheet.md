# Keeping tasks after restart

An application programming interface (API) lets clients create and list tasks. FastAPI handles requests. SQLite stores rows in a file that can outlive a Python process.

**Create** · `POST /tasks`

Submit a title and keep the returned task number.

**Restart** · `stop → start`

Process memory disappears when the worker exits.

**Read** · `GET /tasks`

Compare the exact row with the saved response.

## Interview practice

Which operation creates a task here?

Why compare the returned task number too?

A durable write must be committed and the next worker must open the same store.
