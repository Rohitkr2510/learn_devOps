# `app/` — The Evolving Sample App (Python / FastAPI)

This folder holds the **single tiny Task & Notes API** that evolves from Module 01 (Linux & Shell) all the way to Module 12 (Capstone Platform).

> **Why start this small?** When every line of app code fits on one screen, you can focus on learning **DevOps** (containers, CI/CD, Terraform, Kubernetes, monitoring, security) instead of fighting a giant codebase.

---

## Endpoints

| Method | Path | Purpose | Success Status |
| :--- | :--- | :--- | :--- |
| `GET` | `/health` | Liveness check (tells Docker, Nginx, and K8s the app is awake) | `200 OK` |
| `GET` | `/tasks` | List all tasks currently in memory | `200 OK` |
| `POST` | `/tasks` | Create a new task (`{"title": "..."}`) | `201 Created` |
| `DELETE` | `/tasks/{task_id}` | Delete a task by ID (`404` if missing) | `204 No Content` |

> **Intentional limitation (for now):** Tasks are stored in a Python list in memory (`tasks = []`). Restarting the server wipes all tasks — we will solve that later with a real database and Docker volumes! (We **do** guard `tasks` and `next_id` with a `threading.Lock()` because FastAPI runs `def` endpoints in a threadpool, preventing a race condition where concurrent `POST /tasks` requests could receive duplicate IDs.)

---

## 1. Set Up a Clean Virtual Environment (`venv`)

A **virtual environment** (`venv`) keeps this app's Python packages separate from everything else on your machine. `.venv/` is listed in `.gitignore`, so it is never committed to Git.

Run from the **repository root** (`Learn_DevOps`):

### Windows — Git Bash (recommended if you see a `$` prompt)

```bash
python -m venv app/.venv
source app/.venv/Scripts/activate
python -m pip install --upgrade pip
pip install -r app/requirements-dev.txt
```

### Windows — PowerShell

```powershell
python -m venv app/.venv
app\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r app/requirements-dev.txt
```

### macOS / Linux / WSL2

```bash
python3 -m venv app/.venv
source app/.venv/bin/activate
python3 -m pip install --upgrade pip
pip install -r app/requirements-dev.txt
```

> **Common Windows gotcha:** Running `app\.venv\Scripts\Activate.ps1` inside **Git Bash** fails with `bash: app.venvScriptsActivate.ps1: command not found` because Bash strips backslashes (`\`) and `.ps1` is PowerShell-only. Always use `source app/.venv/Scripts/activate` in Git Bash!

---

## 2. Run the App Locally

```bash
uvicorn app.main:app --reload
```

### Expected Startup Output

```text
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

- Interactive API docs: `http://127.0.0.1:8000/docs`
- OpenAPI schema: `http://127.0.0.1:8000/openapi.json`
- Press **`Ctrl+C`** in that terminal when you want to stop the server.

### Common Log Messages (Don't Panic!)

- **`GET /favicon.ico 404 Not Found`** — totally normal! Browsers automatically request a tiny tab icon; our API doesn't serve one.
- **`ERROR: Attribute "app" not found in module "app.main"`** — happens if you start `uvicorn` before saving `app/main.py`. Saving the file makes `--reload` pick it up automatically.
- **Note:** `--reload` is great for local coding, but we will turn it **off** when packaging for production.

---

## 3. Manual Smoke Test (`curl`)

With `uvicorn` running in terminal 1, run these in a second Git Bash / Linux / macOS / WSL2 terminal:

```bash
curl -s http://127.0.0.1:8000/health; echo
curl -s -i -X POST http://127.0.0.1:8000/tasks -H "Content-Type: application/json" -d '{"title":"Learn Docker"}'; echo
curl -s http://127.0.0.1:8000/tasks; echo
curl -s -i -X DELETE http://127.0.0.1:8000/tasks/1; echo
curl -s -i -X DELETE http://127.0.0.1:8000/tasks/99; echo
```

### Verified Expected Output (2026-12-26)

```text
{"status":"ok"}
HTTP/1.1 201 Created
content-type: application/json

{"id":1,"title":"Learn Docker","done":false}
[{"id":1,"title":"Learn Docker","done":false}]
HTTP/1.1 204 No Content

HTTP/1.1 404 Not Found
content-type: application/json

{"detail":"Task not found"}
```

*(What the HTTP status codes mean: `200 OK` = worked, `201 Created` = new item saved, `204 No Content` = deleted with empty body, `404 Not Found` = item does not exist.)*

---

## 4. Run Automated Tests (`pytest`)

Instead of re-typing `curl` commands after every change, run the automated test suite in `app/tests/test_main.py`:

```bash
python -m pytest -v app/tests
```

Run this command from the repository root with your virtual environment active.

> **Why `python -m pytest` instead of plain `pytest`?** Standalone `pytest` does not automatically add the current folder (`.`) to Python's import path, so `import app.main` fails with `ModuleNotFoundError: No module named 'app'`. Using `python -m pytest` includes the current folder cleanly on every OS.

### Verified Expected Output (2026-12-26)

```text
collected 6 items

app/tests/test_main.py::test_health_returns_ok PASSED      [ 16%]
app/tests/test_main.py::test_create_and_list_tasks PASSED  [ 33%]
app/tests/test_main.py::test_delete_task_and_do_not_reuse_id PASSED [ 50%]
app/tests/test_main.py::test_delete_missing_task_returns_404 PASSED [ 66%]
app/tests/test_main.py::test_create_task_requires_title PASSED [ 83%]
app/tests/test_main.py::test_concurrent_create_tasks_assigns_unique_ids PASSED [100%]

================= 6 passed, 1 warning in 0.51s ==================
```

*(Note: The `StarletteDeprecationWarning` saying `Using httpx with starlette.testclient is deprecated; install httpx2 instead` is a harmless warning from Starlette and does not affect test results.)*

---

## Files in `app/`

| File | Purpose |
| :--- | :--- |
| `__init__.py` | Marks `app` as a Python package so `app.main` imports cleanly |
| `main.py` | The FastAPI app and all 4 endpoints |
| `requirements.txt` | **Runtime-only** dependencies (installed inside production Docker images) |
| `requirements-dev.txt` | Runtime + **test** dependencies (`pytest`, `httpx`) for local dev & CI |
| `tests/test_main.py` | Automated tests verifying every endpoint and `404` edge case |
