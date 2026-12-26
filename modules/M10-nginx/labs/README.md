# Practice sequence

## Guided

**Receive** · `GET /health`

A client asks the proxy for a health report.

**Distribute** · `upstream tasks`

Nginx selects a server from the pool for each request.

**Confirm** · `A → B → A`

Repeated responses should identify both working servers.

## Independent

Two task servers are ready. A third target is offline. Which upstream pool keeps both healthy servers working?

1. Only the offline target
2. Only server A
3. Servers A and B

## Advanced

Remove one healthy server and explain why status alone misses the loss.
