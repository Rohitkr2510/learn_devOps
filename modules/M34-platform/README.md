# M34 · Platform engineering

## Why this matters

A team needs a disposable preview without risking live records. A deployment template is like a house plan. Builders reuse the design but give each house a separate address and keys.

## What you will build

Deploy a second copy of the task application from a shared template, write a draft and retire just the preview.

## Prerequisites and cost

Complete M33. Use Bash and Python 3.12 with FastAPI and Uvicorn. Cost is $0 locally. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). On macOS or Linux open Bash. At the repository root run `./devops setup` once online. Expect `[PASS] Installed app dependencies`.

## Big-picture diagram

```text
Create the primary → Launch a preview → Retire one instance
```

**Create the primary** · `primary.db → Keep me`

A template defines the repeatable steps for starting a service.

**Launch a preview** · `preview.db → Draft`

An empty preview proves it did not inherit the primary task.

**Retire one instance** · `preview stopped → primary readable`

Check both removal and continued access to the original record.

## Step-by-step build

1. Watch the [offline slides](slides.html) and predict the outcome.
2. Run `./devops lab start M34` to create an isolated workspace. Expect three choices.
3. Open `lab/request.json` in the session directory printed by the launcher. Change `preview` to `review-17` and save. This request gives the template a new name and a practice task. Leave the original repository file alone.
4. Run `./devops lab verify M34 --choice N` with your choice number. The launcher uses the installed dependencies and temporary local ports.

How should the preview be provisioned?

1. Reuse the primary database
2. Give each instance its own database and port
3. Remove both instances after review

A successful run includes these lines.

```text
Provisioned review-17 from the service template
Two isolated instances ready
Preview removed. Primary record intact.
[PASS] Verified M34
```

## Break it and fix it

Try the [controlled failure](troubleshooting.md). Use the dashboard under **Performance and chaos** to repeat the same experiment.

## Verify and clean up

Run `./devops lab stop M34` from the root. Expect `[PASS] Removed session`. For direct checks in a Bash shell with the project Python environment active, run `cd modules/M34-platform`, then `bash verify.sh N` with your prediction. Look for `[PASS] M34`. Run `bash cleanup.sh` and expect nothing left to clean up.

## New words added

See the [glossary](../../GLOSSARY.md) for replica, template and readiness. Try the [independent exam](exam/README.md).
