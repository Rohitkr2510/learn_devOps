# M26 · Distributed tracing with OpenTelemetry and Tempo

A trace follows a request across services. A span records one timed operation. OpenTelemetry passes the trace context along the request path and exports spans. Tempo stores them for inspection.

## Before you begin

Build on M25. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-observability` once while online to cache the monitoring services. Expect `[PASS] Observability tools ready`.

## Predict the result

The task read is slow. Which operation should you investigate first among the measured child operations?

1. task.lookup
2. task.encode
3. The Grafana dashboard refresh

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Follow** · `proxy → api`

The proxy span is the parent of the application span. Their durations overlap.

**Compare** · `task.lookup vs task.encode`

Compare sibling durations to isolate the artificial delay in the task lookup.

**Retest** · `before − after`

Compare the same operation on a second request after removing the delay. Report the saving in milliseconds.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M26
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M26 --choice N
```

Expect evidence followed by `[PASS] Verified M26` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M26
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why avoid summing every span in a trace?

Compare matching operations across requests and verify parent links. Two samples demonstrate the repair in this exercise. Use many observations for a production latency claim.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Estimate the percentage reduction in lookup time from your measured spans.

## Connect services through a trace

Read `scripts/observability/service.py`. The proxy creates the first span and injects its context into the outgoing request. The application extracts that context and starts a child span. Two spans inside the application measure looking up task rows and encoding the response. The verifier checks the parent identifiers in Tempo before comparing durations.

Run `./devops observe` from the repository root. Look for two different trace identifiers and the before and after values. Press Enter when you have your measurements.

## Calculate a saving

A lookup that falls from 550 milliseconds to 10 milliseconds saves 540 milliseconds. Divide 540 by 550 and multiply by 100 for a reduction of about 98.2 percent. Repeat with your measured values. The exercise inserts a delay on purpose. A slow lookup in a real system calls for further investigation before changing the database.
