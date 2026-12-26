# M17 · Continuous delivery and rollback

Continuous delivery (CD) keeps a tested release ready to deploy. A rollback returns traffic to a known working application version. Database contents have their own lifetime.

## Before you begin

Build on M16. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-delivery` once while online to cache the application and delivery tools.

## Predict the result

A new task service starts but its task list returns an error. How can you recover the original record?

1. Recreate the database with an empty volume
2. Restart the faulty image
3. Restore the previous application image and keep the database

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Baseline** · `POST /tasks`

Record the newly created task number and title in PostgreSQL.

**Detect** · `GET /tasks → 503`

A status of 503 means the task list is unavailable even though the health endpoint responds.

**Recover** · `GET /tasks → 200`

After changing only the application version, compare the response against the original record.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M17
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M17 --choice N
```

Expect evidence followed by `[PASS] Verified M17` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M17
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why check the original task after rollback?

A rollback repairs application behaviour. Data compatibility still matters. Check saved rows before declaring recovery.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Explain what could happen if a new release deletes an old database column.

## Choose a recovery boundary

Read `lab/probe.py`. The test client creates one task, then uses the read method GET on the task list. The faulty version still responds on the health route. Compare the 503 from the list with the 200 expected after rollback. Check the title and number against the saved response.

Only the application container needs replacing. The database stays on a private Docker network with no host port and uses trust authentication for disposable practice data. Keep this setup local. In a real release check that older code can still read the current database format before rolling back.
