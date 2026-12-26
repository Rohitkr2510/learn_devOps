# Cloud architecture and access simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Store** · `tasks/task.json`

The practice bucket keeps a single task file in temporary storage.

**Request** · `GET /tasks/task.json`

Each client asks the same local server to read the same object with its own temporary credential.

**Authorize** · `reader 200 · guest 403`

The reader receives the original bytes. The forbidden response contains no file data.
