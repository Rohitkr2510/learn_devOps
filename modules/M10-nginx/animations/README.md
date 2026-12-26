# Routing with Nginx simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Receive** · `GET /health`

A client asks the proxy for a health report.

**Distribute** · `upstream tasks`

Nginx selects a server from the pool for each request.

**Confirm** · `A → B → A`

Repeated responses should identify both working servers.
