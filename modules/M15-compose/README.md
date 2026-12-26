# M15 · A durable Compose stack

Docker Compose starts related services together. An Nginx proxy forwards requests to the task application. A named volume gives the SQLite file a lifetime independent of its container.

## Before you begin

Build on M14. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-offline` once while online to cache the task image and Nginx.

## Predict the result

Recreate the stack and recover the original task. Where should the database live?

1. Container writable layer
2. Named volume mounted at the data folder
3. Process memory

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Write** · `POST /tasks`

The proxy forwards a new task to the application.

**Recreate** · `docker compose down`

The ordinary shutdown preserves named volumes. Recreate both services.

**Prove** · `GET /tasks`

Compare the exact record through the proxy before the lab removes its private resources.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M15
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M15 --choice N
```

Expect evidence followed by `[PASS] Verified M15` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M15
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Local release with PostgreSQL

The quick exercise uses SQLite. Now run the same task actions through a web page, an Nginx proxy, FastAPI and a separate PostgreSQL database. Use Bash from the repository root with Docker Compose 2.23.1 or newer. The first build downloads images and Python dependencies. Allow a few minutes. Use practice data only. The database trusts clients on its private network and has no published port. Keep this configuration local.

```bash
cd modules/M15-compose/lab
docker compose -p learner-notebook up -d --build --wait
docker compose -p learner-notebook port site 8080
```

Expect three healthy services and an address like `127.0.0.1:49152`. Open the printed address with `http://` in your browser. Save a task and record its title. The page should show one saved item on a fresh installation.

```bash
docker compose -p learner-notebook down
docker compose -p learner-notebook up -d --no-build --pull never --wait
docker compose -p learner-notebook port site 8080
```

Open the newly printed address. The port may change. The original task should still appear because the named volume survived. Run `docker compose -p learner-notebook down` to remove the containers and keep your data. Only if you want to erase this notebook, add `-v` to that shutdown command.

To check the whole release automatically from this folder, run `bash prove.sh`. Expect `[PASS] PostgreSQL task survived stack recreation`. This test creates and removes its own project and data. Your notebook remains separate.

## Explain your decision

Which shutdown would erase the practice data?

Removing volumes removes stored rows. Keep destructive cleanup separate from a restart drill.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Recreate only the proxy and predict what happens to the rows.
