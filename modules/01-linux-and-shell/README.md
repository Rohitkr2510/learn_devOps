# Module 01: Linux & Shell

> **Interactive Visual Walkthrough:** Open [slides.html](slides.html) in any browser for animated diagrams, live log-pipeline simulation, command playback, and `SIGPIPE`/`pipefail` visuals (works 100% offline).

## Why This Matters

Imagine your restaurant gets 500 phone orders a night and writes every call in a paper notebook. Flipping page by page takes forever — a **shell** (like **Bash**) lets you answer *"how many orders failed?"* or *"back up today's recipes"* in **one second** with tiny reusable scripts. Almost every server, Docker container, and CI runner on Earth runs Linux and Bash!

## What You Will Build

Two real, portable Bash scripts wired directly to our FastAPI app:

1. **`lab/analyze_logs.sh`** — reads a Uvicorn HTTP log (`lab/sample_app.log`), counts total requests, `2xx`/`4xx`/`5xx` status codes, and prints the top 3 busiest endpoints.
2. **`lab/backup_app.sh`** — creates a timestamped compressed backup (`.tar.gz`) of `app/main.py` and `app/requirements.txt` (skipping `.venv/` and caches!).

> **Self-study tip:** For this repo's hands-on flow, runnable scripts are already placed in `lab/`. If you want extra practice, clear a script and rewrite it yourself — `solution/` holds the clean reference copy.

## Prerequisites & Cost

- **Cost:** $0 (100% local)
- **Tools:** Bash (**Git Bash** on Windows, **WSL2**, **macOS**, **Linux**, or **GitHub Codespaces**). Use tar for backups.

## Big-Picture Diagram

```text
sample_app.log ──> grep / awk / sort / uniq ──> Summary report (counts + top 3 URLs)

app/main.py       ┐
                  ├──> tar -czf ──> backups/app-backup-YYYYMMDD-HHMMSS-1234.tar.gz
app/requirements.txt ┘
```

*(Notice we skip `app/.venv/` — backups should hold source code and dependency lists, never gigabytes of reinstallable packages.)*

## Step-by-Step Run

Move into Module 01 from the repository root:

```bash
cd modules/01-linux-and-shell
```

### Step 1: Peek at the Sample Log

What this does: prints the first 5 lines and total line count of our simulated FastAPI log.

```bash
head -n 5 lab/sample_app.log
wc -l lab/sample_app.log
```

Expected output:

```text
INFO:     127.0.0.1:51001 - "GET /health HTTP/1.1" 200 OK
INFO:     127.0.0.1:51002 - "GET /health HTTP/1.1" 200 OK
INFO:     127.0.0.1:51003 - "GET /favicon.ico HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:51004 - "POST /tasks HTTP/1.1" 201 Created
INFO:     127.0.0.1:51005 - "GET /tasks HTTP/1.1" 200 OK
18 lab/sample_app.log
```

### Step 2: Run the Log Analyzer (`grep`, `awk`, `sort`, `uniq`)

What this does: runs `lab/analyze_logs.sh` to summarize status codes and find the 3 busiest endpoints.

```bash
bash lab/analyze_logs.sh
```

Expected output:

```text
=== Log Summary: sample_app.log ===
Total requests: 18
2xx (Success):  13
4xx (Client):   3
5xx (Server):   2

Top 3 Endpoints:
      7 /tasks
      6 /health
      1 /unknown
```

*(Note: The third line may show any of the 5 endpoints tied at `1` depending on `sort` order.)*

### Step 3: Create a Safe Timestamped Backup (`tar` + `gzip`)

What this does: creates `backups/app-backup-<timestamp>-<process-number>.tar.gz` containing only `app/main.py` and `app/requirements.txt`.

```bash
bash lab/backup_app.sh
```

Expected output (timestamp will match your clock):

```text
Backup created: .../modules/01-linux-and-shell/backups/app-backup-20261226-121500-1234.tar.gz
Contents:
app/main.py
app/requirements.txt
```

### Step 4: Check the OS Difference (Windows vs Linux/macOS)

- **Windows Git Bash / WSL2 / macOS / Linux:** All commands above work as written!
- **Windows PowerShell:** Does **not** run Bash commands (`head`, `wc`, `grep`, `awk`) natively — switch to **Git Bash**, **WSL2**, or **Codespaces**.

## Break It & Fix It

Open [troubleshooting.md](troubleshooting.md) and try both safe failure drills (missing log file and execute permissions) so real Linux errors stop feeling scary.

## Verify & Clean Up

From this module folder, run [verification](verify.sh) and then [cleanup](cleanup.sh). See the [local setup guide](../../00-start-here/03-setup-local.md) if a tool is missing.

```bash
bash verify.sh
bash cleanup.sh
```

- `bash verify.sh` runs 11 automated checks covering syntax, exact counts, error handling, archive contents, and `.venv` exclusion.
- `bash cleanup.sh` removes files matching the lab archive naming pattern. Keep personal backups elsewhere. A second cleanup reports `Removed 0 lab archive(s).`

## New Words Added to `GLOSSARY.md`

- **Bash**, **chmod**, **CRLF / LF**, **grep / awk**, **Shell**, **tar / gzip**
