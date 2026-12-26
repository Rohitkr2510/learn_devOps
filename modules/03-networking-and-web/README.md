# Module 03: Networking & HTTP

> **Interactive Visual Walkthrough:** Open [slides.html](slides.html) in any browser for an interactive reverse-proxy packet router, URL anatomy, Nginx comparison, and live `502 Bad Gateway` simulation (works 100% offline).

## Why This Matters

Think of a restaurant host standing at the **front door**. Customers never walk straight into the hot kitchen — they tell the host what they want, the host blocks anyone trying to walk into the staff-only safe, and forwards valid orders to the chefs. In DevOps, that front door is a **reverse proxy** (like **Nginx**), talking over **IP addresses, ports, and HTTP**.

## What You Will Build

A real working front door in front of our FastAPI app — for **$0 with zero extra installs**:

1. **`lab/mini_proxy.py`** — a tiny Python stdlib reverse proxy on `127.0.0.1:8080` that forwards requests to FastAPI (`127.0.0.1:8000`), stamps `X-Forwarded-By: learn-devops-proxy` and `X-Proxy-Latency-Ms`, blocks `/secret` with `403 Forbidden`, and returns **`502 Bad Gateway`** if FastAPI goes down!
2. **`lab/nginx.conf`** — the equivalent host-mode Nginx config *(note: in Module 04 Docker Compose, `127.0.0.1` means the Nginx container itself, so we replace it with the Compose service name `api:8000`)*.
3. **`lab/inspect_http.sh`** — inspects headers, status codes, and blocked routes with `curl -i`.

## Prerequisites & Cost

- **Cost:** $0 (100% local)
- **Tools:** Python 3.12 (`app/.venv` from earlier) + `curl` + Bash (**Git Bash**, **WSL2**, **macOS**, **Linux**, or **GitHub Codespaces**)

## Big-Picture Diagram

```text
Browser / curl ──> 127.0.0.1:8080 (Reverse Proxy: mini_proxy.py / Nginx)
                      ├── /secret  ──> 403 Forbidden (blocked at front door!)
                      └── /*       ──> 127.0.0.1:8000 (FastAPI Task API)
                                         ├── running ──> 200 / 201 / 404 + X-Forwarded-By
                                         └── stopped ──> 502 Bad Gateway
```

## Step-by-Step Run

### Step 1: Run Automated Verification First (Easiest!)

`verify.sh` automatically starts FastAPI on temporary port `18000` and the proxy on `18080`, checks the proxy (including `DELETE` `204` with no `Content-Length` and stopping FastAPI to prove **`502 Bad Gateway`**!), and cleans up both processes automatically:

```bash
cd modules/03-networking-and-web
bash verify.sh
```

Expected output:

```text
Verifying Module 03: Networking & HTTP
[PASS] lab/inspect_http.sh syntax is valid
[PASS] lab/mini_proxy.py syntax is valid
[PASS] lab/nginx.conf includes proxy_pass and 403 block rule
[PASS] FastAPI backend reachable on http://127.0.0.1:18000/health
[PASS] Reverse proxy reachable on http://127.0.0.1:18080/health
[PASS] proxy forwards /health (200) and stamps X-Forwarded-By header
[PASS] Created and read task 1 (201, 200)
[PASS] Deleted only task 1 (204, no Content-Length) and confirmed removal
[PASS] proxy blocks /secret?bypass=1 with 403 Forbidden
[PASS] proxy forwards upstream 404 Not Found cleanly
[PASS] proxy returns 502 Bad Gateway when FastAPI backend is down

All Module 03 checks passed! Run 'bash cleanup.sh' when finished.
```

### Step 2: Optional — Watch Live Traffic Yourself (3 Terminals)

- **Terminal 1 (repo root, `.venv` active):** `uvicorn app.main:app --port 8000`
- **Terminal 2 (repo root):** `python modules/03-networking-and-web/lab/mini_proxy.py`
- **Terminal 3 (repo root):** `bash modules/03-networking-and-web/lab/inspect_http.sh`

Expected output snippets from Terminal 3:

```text
HTTP/1.0 200 OK
...
X-Forwarded-By: learn-devops-proxy
X-Proxy-Latency-Ms: 2.1
{"status":"ok"}

HTTP/1.0 201 Created
{"id":1,"title":"Learn Networking","done":false}

HTTP/1.0 403 Forbidden
{"detail":"Blocked by reverse proxy"}

HTTP/1.0 404 Not Found
{"detail":"Not Found"}
```

*(Press `Ctrl+C` in Terminals 1 & 2 when finished!)*

### Step 3: Compare `mini_proxy.py` With Real `nginx.conf`

Open [lab/nginx.conf](lab/nginx.conf) — notice `proxy_pass`, `return 403`, and `add_header X-Forwarded-By` express the exact same rules in Nginx syntax!

## OS Notes

- **Windows Git Bash / WSL2 / macOS / Linux:** `bash verify.sh` and `inspect_http.sh` work identically (on Windows, `verify.sh` automatically detects `app/.venv/Scripts/python.exe`).
- **Windows PowerShell:** Use `curl.exe -i http://127.0.0.1:8080/health` (because plain `curl` in PowerShell is an alias for `Invoke-WebRequest`); run `.sh` scripts in Git Bash or WSL2.

## Break It & Fix It

See [troubleshooting.md](troubleshooting.md) to trigger a live **`502 Bad Gateway`**, inspect port collisions, and trace DNS with `curl -v`!

## Verify & Clean Up

From this module folder, run [verification](verify.sh) and then [cleanup](cleanup.sh). See the [local setup guide](../../00-start-here/03-setup-local.md) if a tool is missing.

```bash
bash verify.sh
bash cleanup.sh
```

## New Words Added to `GLOSSARY.md`

- **502 Bad Gateway**, **HTTP Header**, **IP Address & Port**, **localhost / 127.0.0.1**, **Nginx**
