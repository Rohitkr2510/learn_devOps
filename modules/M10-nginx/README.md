# M10 · Routing with Nginx

A reverse proxy accepts traffic and forwards it to an upstream service. Nginx can alternate between healthy servers so one process need not serve every request.

## Before you begin

Build on M09. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-offline` once while online to cache the task image and Nginx.

## Predict the result

Two task servers are ready. A third target is offline. Which upstream pool keeps both healthy servers working?

1. Only the offline target
2. Only server A
3. Servers A and B

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Receive** · `GET /health`

A client asks the proxy for a health report.

**Distribute** · `upstream tasks`

Nginx selects a server from the pool for each request.

**Confirm** · `A → B → A`

Repeated responses should identify both working servers.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M10
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M10 --choice N
```

Expect evidence followed by `[PASS] Verified M10` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M10
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why inspect several responses?

A single response proves one route. Look for both backend addresses and successful results across requests.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Remove one healthy server and explain why status alone misses the loss.
