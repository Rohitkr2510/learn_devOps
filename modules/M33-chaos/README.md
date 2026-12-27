# M33 · Chaos engineering and resilience testing

Chaos engineering tests a prediction by causing a small, controlled failure. We expect every queued task to leave exactly one saved result after a worker stops.

Like checking off a parcel only when its receipt is filed, the worker saves the result and marks the job done together.

## Before you begin

Continue from M32. Use Bash at the repository root on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Run `./devops setup` once online for M32. Expect `[PASS] Installed app dependencies`. Both labs then run locally.

## Predict the outcome

A worker stops midway through a write. Which observation proves recovery here?

1. A replacement process started
2. The queue looks empty
3. Every original task has one matching result after redelivery

Watch the [animated steps](slides.html). The commands in the illustrations describe the temporary lab. Use the launcher for the actual experiment.

## Read the evidence

The worker uses SQLite, a database stored in one file. We interrupt the second job after one committed result. While the dependency is unavailable the worker must leave five jobs pending. Restoring it lets the next run finish. This guarantee covers local database changes only.

**Queue tasks** · `pending = 6`

A worker processes jobs from a waiting list called a queue.

**Interrupt a write** · `insert → stop → rollback`

A transaction groups changes so an interruption before commit leaves no partial result.

**Restart and repeat** · `6 tasks → 6 distinct results`

A unique task number makes redelivery safe. Compare titles and counts after a second run.

## Run the exercise

In the learning dashboard choose **Performance and chaos**, open this module and start the lab. Select one response and verify. The terminal path uses a separate session.

```bash
./devops lab start M33
```

Expect three choices and a session path. Replace N with your chosen number.

```bash
./devops lab verify M33 --choice N
```

Read the evidence before the final `[PASS] Verified M33` or retry hint. Each attempt uses disposable resources. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M33
```

Expect the session to be removed.

## Independent investigation

Predict the committed and pending counts after interruption. Compare your prediction with the printed observations. Stop if a committed result disappears.

## Take it further

Consider an email sent before commit. A rollback cannot recall it. Design a recipient that remembers previously processed task numbers.
