# Practice sequence

## Guided

**Store** · `tasks/task.json`

The practice bucket keeps a single task file in temporary storage.

**Request** · `GET /tasks/task.json`

Each client asks the same local server to read the same object with its own temporary credential.

**Authorize** · `reader 200 · guest 403`

The reader receives the original bytes. The forbidden response contains no file data.

## Independent

The reader needs the task archive. A guest on the same network must receive no bytes. Which read policy fits?

1. Allow both callers
2. Deny both callers
3. Grant the reader alone

## Advanced

Add an unknown identity and specify the expected response.
