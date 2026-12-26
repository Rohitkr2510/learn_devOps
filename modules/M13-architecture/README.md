# M13 · Keeping tasks after restart

An application programming interface (API) lets clients create and list tasks. FastAPI handles requests. SQLite stores rows in a file that can outlive a Python process.

## Before you begin

Build on M12. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3. Run `./devops setup` once to install FastAPI and the test client.

## Predict the result

Two app processes run in sequence. Where should both look for the same task?

1. Separate temporary files
2. In-memory lists
3. One shared database file

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Create** · `POST /tasks`

Submit a title and keep the returned task number.

**Restart** · `stop → start`

Process memory disappears when the worker exits.

**Read** · `GET /tasks`

Compare the exact row with the saved response.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M13
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M13 --choice N
```

Expect evidence followed by `[PASS] Verified M13` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M13
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Move from a file to a database service

Open `app/persistent.py` at the repository root. Follow a submitted title from the request into a parameterized insert. The transaction commits before the response leaves the server. In the guided exercise both processes use one SQLite file. With `TASK_STORE=postgres`, the same endpoints use a PostgreSQL server named `db`. The M15 project starts that server and proves recovery through a browser-facing proxy. The original lessons keep their in-memory application.

## Explain your decision

Why compare the returned task number too?

A durable write must be committed and the next worker must open the same store.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Create two tasks with the same title and check their numbers after restart.
