# Troubleshooting — Module 04: Docker & Containers

## Break It & Fix It Drills

### Drill 1: Why `127.0.0.1:8000` Breaks Inside Docker Compose

1. In Module 03, `nginx.conf` pointed to `server 127.0.0.1:8000;` — that worked because Nginx and FastAPI shared your laptop.
2. **Inside Docker Compose**, every container has its **own** `127.0.0.1`! So `127.0.0.1:8000` inside `proxy` talks to `proxy` itself (nothing listening!) → **`502 Bad Gateway`**.
3. **Fix:** Always use the Compose **service name** (`server api:8000;`) — Docker provides automatic private DNS inside the Compose network!

### Drill 2: Inspect Container Logs & Health

```bash
docker compose -f lab/docker-compose.yml logs --tail=30 api
docker compose -f lab/docker-compose.yml logs --tail=30 proxy
```

Look for `Application startup complete.` in `api` logs and HTTP request lines in `proxy` logs.

---

## Common Beginner Errors (Real Ones We Hit!)

- **Error (WSL2 / Linux):** `permission denied while trying to connect to the docker API at unix:///var/run/docker.sock`  
  **Fix:** Add your user to the `docker` group:

  ```bash
  sudo usermod -aG docker "$USER"
  ```

  *(Note: If `newgrp docker` prints `Command 'newgrp' not found` on minimal Ubuntu, **no extra install is needed** — just close and reopen your WSL2 Ubuntu terminal! Then check `id -nG` includes `docker` and run `docker run --rm hello-world`.)*

- **Error (Git Bash on Windows):** `bash: docker: command not found`  
  **Fix:** Docker Engine runs inside **WSL2 Ubuntu** (or enable **Docker Desktop → Settings → Resources → WSL Integration** and restart your terminal). Run Module 04+ inside **WSL2 Ubuntu**.

- **Error:** `Bind for 127.0.0.1:8080 failed: port is already allocated`  
  **Fix:** Something else is using `8080`. Stop it or pass another port: `PROXY_PORT=19080 docker compose -f lab/docker-compose.yml up -d --wait`.

- **Error:** `nginx: [emerg] "events" directive is not allowed here`  
  **Fix:** A full `nginx.conf` (containing `events {}` and `http {}`) must be mounted at `/etc/nginx/nginx.conf`, **not** `/etc/nginx/conf.d/default.conf`.

- **Error (WSL2):** `: invalid option name: pipefail` (looks garbled like `: invalid option namet: pipefail`)  
  **Fix:** The `.sh` file has Windows **CRLF (`\r\n`)** line endings. Convert it to **LF (`\n`)** (in VS Code click **CRLF → LF** in the bottom-right status bar, or run `sed -i 's/\r$//' verify.sh cleanup.sh`).

- **Gotcha (Docker Compose v5):** `docker compose port api 8000` prints `:0` (not blank) when no host port is published — our `verify.sh` checks for both empty output and `:0`.
