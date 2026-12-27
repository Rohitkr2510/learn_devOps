# M24 · Monitoring with Prometheus and Grafana

A metric is a number sampled over time. Prometheus collects measurements from the task proxy. Grafana displays them. The training alert fires when the latest task read stays above 250 milliseconds for two seconds of evaluation.

## Before you begin

Build on M23. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-observability` once while online to cache the monitoring services. Expect `[PASS] Observability tools ready`.

## Predict the result

The SlowTask alert disappears. Which evidence proves recovery?

1. The chart is blank
2. The scrape still succeeds and the slow gauge returns to zero
3. The monitoring process stopped

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Observe** · `up = 1`

Prometheus can reach the proxy. Check that the initial slow gauge is zero.

**Trigger** · `task_slow = 1`

Two delayed reads leave the gauge at one long enough for the alert to fire.

**Recover** · `task_slow = 0`

Fast traffic clears the alert. Verify that the target remains reachable.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M24
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M24 --choice N
```

Expect evidence followed by `[PASS] Verified M24` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M24
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why can the last-read gauge mislead you during quiet periods?

A gauge represents a current value. Compare it with the request counters and target health before claiming recovery.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Explain what the gauge shows if traffic stops immediately after a slow request.

## Investigate a missing alert

Read `scripts/observability/alerts.yaml` in the repository. Prometheus checks the last-read gauge every second. The rule must remain true for two seconds before it fires. That is a time requirement on the sampled condition, not a count of failed requests. The lab deliberately pauses after the delayed requests so you can see the transition.

From the repository root run `./devops observe`. Open the printed address for **Task service incident**. Compare the spike in the first panel with the counter for slow reads. Look for `SlowTask firing` and `SlowTask cleared` in the terminal. Press Enter to remove the practice stack.

## On-call question

What would happen if the proxy stopped reporting? A missing series could make the alert disappear. The verifier separately requires a successful scrape. For a busy service you could instead measure the fraction of slow requests over a rolling interval and alert separately when a target goes missing.
