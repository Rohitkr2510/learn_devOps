# Troubleshooting — Module 03: Networking & HTTP

## Break It & Fix It Drills

### Drill 1: Trigger `502 Bad Gateway` on Purpose

1. Start only the proxy (leave FastAPI **stopped**):

   ```bash
   python modules/03-networking-and-web/lab/mini_proxy.py
   ```

2. In another terminal, run:

   ```bash
   curl -i http://127.0.0.1:8080/health
   ```

3. **Expected Symptom:** `HTTP/1.0 502 Bad Gateway` with `{"detail": "Upstream backend is unreachable (is FastAPI running?)"}`.
4. **Why It Matters:** In real production apps, **`502 Bad Gateway`** almost always means *"the front door (Nginx / Load Balancer / Ingress) is healthy, but the app behind it crashed or isn't listening on the expected port!"*
5. **Fix:** Start FastAPI (`uvicorn app.main:app --port 8000`) and retry — instant `200 OK`!

### Drill 2: Inspect the Full HTTP Conversation (`curl -v`)

```bash
curl -v http://127.0.0.1:8080/health
```

Look for `>` (what your client sent) and `<` (what the proxy replied), including `X-Forwarded-By` and `X-Proxy-Latency-Ms`.

---

## Common Beginner Errors

- **Error:** `OSError: [Errno 98] Address already in use` (or Windows `WinError 10048`)  
  **Fix:** Another server is already listening on port `8000` or `8080`. Stop it with `Ctrl+C`, or pass a free port (`--listen-port 8081` or `APP_PORT=19000 PROXY_PORT=19080 bash verify.sh`).

- **Error:** `curl: (7) Failed to connect to 127.0.0.1 port 8080`  
  **Fix:** The proxy is not running yet (or crashed). Check Terminal 2 for startup errors.

- **Error:** `Invoke-WebRequest` errors when typing `curl -i` on Windows  
  **Fix:** You're in PowerShell, where `curl` is aliased to `Invoke-WebRequest`. Run `curl.exe -i ...` or switch to **Git Bash**.
