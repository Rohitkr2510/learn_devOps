# `app/` — The Evolving Sample App (Python / FastAPI)

This folder holds the **single tiny Task & Notes API** that grows with you from Module 01 to Module 12.

> **Status:** Not built yet! We will build this together hands-on at the start of **Phase 3** in `devops-tutor` mode so you understand every single line before containerizing and deploying it.

Planned minimal endpoints:

- `GET /health` — liveness/readiness check (used later by Docker, Nginx, and Kubernetes probes)
- `GET /tasks` — list tasks
- `POST /tasks` — create a task
- `DELETE /tasks/{id}` — delete a task
