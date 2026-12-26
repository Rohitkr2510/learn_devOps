# Module 04: Docker & Containers

> **Interactive Visual Walkthrough:** Open [slides.html](slides.html) in any browser for an animated multi-stage build visualizer, `.dockerignore` filter gate, interactive Dockerfile explorer, and Docker Compose DNS network simulator (works 100% offline).

## Why This Matters

Every beginner hits **"it works on my laptop, why did it break on the server?"** — different Python versions, missing packages, or Windows vs Linux quirks. **Docker** packs your app and its exact environment into one sealed, portable shipping container that runs identically on WSL2, macOS, Linux, GitHub Actions, and cloud Kubernetes clusters!

## What You Will Build

A **production-style, hardened 2-container stack** for our FastAPI Task API — running 100% locally for **$0**:

1. **Root [.dockerignore](../../.dockerignore)** — blocks `.venv/`, `.git/`, `.env`, tests, and Markdown docs from ever entering the image.
2. **[lab/Dockerfile](lab/Dockerfile)** — multi-stage build (`python:3.12-slim-trixie`), dedicated non-root user (`appuser`), built-in Python `HEALTHCHECK`, and **no `--reload`** flag.
3. **[lab/nginx.conf](lab/nginx.conf)** — real **Nginx `1.30-alpine`** routing to the Compose service name **`api:8000`** *(not `127.0.0.1:8000`!)*, blocking `/secret` with `403`, and stamping `X-Forwarded-By: learn-devops-nginx`.
4. **[lab/docker-compose.yml](lab/docker-compose.yml)** — launches `api` (private internal network, `read_only: true`, `no-new-privileges`) behind `proxy` (`127.0.0.1:8080` localhost only) with health-gated `depends_on`.

## Prerequisites & Cost

- **Cost:** $0 (100% local)
- **Tools:** **WSL2 Ubuntu**, **macOS**, **Linux**, or **GitHub Codespaces** with Python 3, curl and **Docker Engine + Docker Compose v2+** (`docker --version` & `docker compose version`).
- **Windows tip:** Run this module inside your **WSL2 Ubuntu** terminal (not Git Bash or PowerShell).

## Big-Picture Diagram

```text
Host laptop:  http://127.0.0.1:8080
                       │
          ┌────────────▼─────────────────────────────┐
          │   Docker Compose Network (private DNS)   │
          │                                          │
          │  ┌────────────────┐    ┌──────────────┐  │
          │  │ proxy          │───>│ api          │  │
          │  │ nginx:1.30     │    │ FastAPI      │  │
          │  │ blocks /secret │    │ USER appuser │  │
          │  │ :8080 (pub)    │    │ :8000 (priv) │  │
          │  └────────────────┘    └──────────────┘  │
          └──────────────────────────────────────────┘
```

*(Notice `api:8000` publishes **no** host port — traffic must pass through Nginx first!)*

## Step-by-Step Run (in WSL2 Ubuntu / Linux / macOS / Codespaces)

Move into Module 04 from the repository root:

```bash
cd modules/04-docker-and-containers
```

### Step 1: Run Automated Verification (`verify.sh`)

What this does: builds the multi-stage image, starts both containers on temporary port `18080`, verifies the non-root user identifier (UID), private `api:8000`, `.dockerignore`, Nginx `200`/`201`/`204`/`403` routes, and tears the stack down automatically via `trap ... EXIT`!

```bash
bash verify.sh
```

Each check uses a separate Docker Compose project and image tag. It reads the task number returned by the app, so your number may differ. On failure, save the last log lines printed before the test containers are removed. To switch ports, run `PROXY_PORT=18081 bash verify.sh`.

Expected output

```text
Verifying Module 04: Docker & Containers
[PASS] Docker Engine is installed and reachable
[PASS] Docker Compose v2+ plugin is available
[PASS] lab/docker-compose.yml syntax is valid
Building multi-stage FastAPI image and starting Compose stack (may take ~30s first time)...
[PASS] Compose stack built and reached healthy state
[PASS] api container runs as non-root user (uid=10001)
[PASS] image keeps .venv and .git out of /app
[PASS] api:8000 is private (no host port published directly)
[PASS] Nginx forwards /health (200) and stamps X-Forwarded-By
[PASS] Created and read task 1 (201, 200)
[PASS] Deleted only task 1 (204, no Content-Length) and confirmed removal
[PASS] Nginx blocks /secret?bypass=1 with 403 Forbidden

All Module 04 checks passed! Verification stack removed.
```

*(Explicit numeric UID/GID `10001:10001` satisfies Hadolint `DL3066` and Kubernetes `runAsNonRoot: true`! Verified image size on WSL2 Ubuntu: **`48.9 MB` content / `202 MB` disk usage** for `learn-devops-api:mod04`.)*

### Step 2: Optional — Run the Stack Interactively & Inspect It

```bash
docker compose -f lab/docker-compose.yml up -d --build --wait
docker compose -f lab/docker-compose.yml ps
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/secret?bypass=1
docker images learn-devops-api:mod04
```

Expected output snippets:

```text
SERVICE   STATUS                    PORTS
api       Up ... (healthy)          8000/tcp
proxy     Up ... (healthy)          127.0.0.1:8080->8080/tcp

HTTP/1.1 200 OK
...
X-Forwarded-By: learn-devops-nginx
{"status":"ok"}

HTTP/1.1 403 Forbidden
{"detail":"Blocked by reverse proxy"}
```

When finished, tear down cleanly:

```bash
bash cleanup.sh
```

## Break It & Fix It

Open [troubleshooting.md](troubleshooting.md) — includes the **real WSL2 `docker.sock` permission + `newgrp not found` fix**, `502 Bad Gateway` when Nginx uses `127.0.0.1` instead of `api:8000`, and port-collision tips!

## Verify & Clean Up

From this module folder, run [verification](verify.sh) and then [cleanup](cleanup.sh). See the [local setup guide](../../00-start-here/03-setup-local.md) if a tool is missing.

```bash
bash verify.sh
bash cleanup.sh
```

- `bash verify.sh` runs automated checks covering Docker, Compose, build, non-root user, `.dockerignore`, private backend port, and real Nginx routing.
- `bash cleanup.sh` stops the interactive `learn-devops-mod04` containers and removes their network. This clears in-memory tasks. Images stay cached for the next build. Expect `Module 04 Compose stack cleaned up.`

## New Words Added to `GLOSSARY.md`

- **.dockerignore**, **Docker Compose**, **Docker Engine / Daemon**, **Healthcheck**, **Multi-stage Build**, **Non-root User**
