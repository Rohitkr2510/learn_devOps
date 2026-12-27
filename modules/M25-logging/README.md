# M25 · Centralized logging with Loki and Alloy

A log is a record of an event. The proxy forwards a task read to the application. Each writes a structured line. Grafana Alloy collects the files and ships them to Loki so you can search one place.

## Before you begin

Build on M24. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-observability` once while online to cache the monitoring services. Expect `[PASS] Observability tools ready`.

## Predict the result

Many task requests reach the same route in one second. What links exactly one proxy event to one application event?

1. The route alone
2. The nearest timestamp
3. The shared trace identifier

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Collect** · `job = tasks`

Alloy tails the two practice files. A job label narrows the search to the task system.

**Filter** · `trace_id`

Use the slow request identifier to filter the body of each line.

**Compare** · `proxy → api`

Both events should carry the same identifier and route. Their durations overlap.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M25
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M25 --choice N
```

Expect evidence followed by `[PASS] Verified M25` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M25
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why keep a unique identifier in the line instead of a stream label?

Use labels with a small stable set of values to select streams. Then filter their content for a single request.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Compare the two durations. What could account for the difference?

## Follow one task read

Open `scripts/observability/practice.alloy`. The file matcher finds two files on a shared volume. Each line includes the service, route, duration and trace identifier. The collector forwards both files to Loki. No raw credentials or task titles are needed.

From the repository root run `./devops observe` and copy the first trace identifier printed after `SlowTask firing`. Look for that value in the lower Grafana panel. The verifier uses this Loki query pattern with the identifier in place of TRACE.

```text
{job="tasks"} |= "TRACE"
```

Expect one logical request with two viewpoints. The proxy measures forwarding and waiting, while the application measures the work inside it. Subtract the application duration from the proxy duration to estimate overhead. Adding them would count overlapping work twice. Press Enter in the terminal to finish.
