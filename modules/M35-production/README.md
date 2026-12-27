# M35 · Final production capstone

## Why this matters

A release can break real work while a status page stays green. Like a shop with working lights but a broken till, the service needs a test of what users actually do.

## What you will build

Recover three copies of the task service under read traffic and produce a timestamped incident report.

## Prerequisites and cost

Complete M34. Use Bash and Python 3.12 with FastAPI and Uvicorn. Cost is $0 locally. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). On macOS or Linux open Bash. At the repository root run `./devops setup` once online. Expect `[PASS] Installed app dependencies`.

## Big-picture diagram

```text
Establish baseline → Identify both faults → Recover and prevent
```

**Establish baseline** · `3 replicas → 3 saved orders`

A replica is one running copy of a service. Here all three use the same local database.

**Identify both faults** · `health 200 → tasks 503`

A process can respond to health checks while task reads are unavailable.

**Recover and prevent** · `stable × 3 → reject candidate`

Compare every order after rollback and block the faulty build with a task-read check.

## Step-by-step build

1. Watch the [offline slides](slides.html) and predict the outcome.
2. Run `./devops lab start M35` to create an isolated workspace. Expect three choices.
3. Run `./devops lab verify M35 --choice N` with your choice number. The launcher uses the installed dependencies and temporary local ports.

One process is down and another returns errors for tasks. What is the safest response?

1. Keep the ready copy serving and restore both failed copies to stable
2. Restart every copy together
3. Admit any process that answers health checks

A successful run includes these lines.

```text
Three ready replicas
Failed reads 0. Missing orders 0.
[PASS] Verified M35
```

## Break it and fix it

Try the [controlled failure](troubleshooting.md). Use the dashboard under **Performance and chaos** to repeat the same experiment.

## Verify and clean up

Run `./devops lab stop M35` from the root. Expect `[PASS] Removed session`. For direct checks in a Bash shell with the project Python environment active, run `cd modules/M35-production`, then `bash verify.sh N` with your prediction. Look for `[PASS] M35`. Run `bash cleanup.sh` and expect nothing left to clean up.

## New words added

See the [glossary](../../GLOSSARY.md) for replica, template and readiness. Try the [independent exam](exam/README.md).
