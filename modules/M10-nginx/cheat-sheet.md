# Routing with Nginx

A reverse proxy accepts traffic and forwards it to an upstream service. Nginx can alternate between healthy servers so one process need not serve every request.

**Receive** · `GET /health`

A client asks the proxy for a health report.

**Distribute** · `upstream tasks`

Nginx selects a server from the pool for each request.

**Confirm** · `A → B → A`

Repeated responses should identify both working servers.

## Interview practice

What is an upstream here?

Why inspect several responses?

A single response proves one route. Look for both backend addresses and successful results across requests.
