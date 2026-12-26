# Cloud architecture and access

A storage bucket groups objects under names. A network request carries a credential that identifies the caller. A policy decides which actions that identity may perform. This local model gives two callers different credentials.

**Store** · `tasks/task.json`

The practice bucket keeps a single task file in temporary storage.

**Request** · `GET /tasks/task.json`

Each client asks the same local server to read the same object with its own temporary credential.

**Authorize** · `reader 200 · guest 403`

The reader receives the original bytes. The forbidden response contains no file data.

## Interview practice

What identifies the caller in this model?

Why test a forbidden read as well as a successful one?

Reachability and permission are separate. Compare both status and body for each identity.
