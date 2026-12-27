# M27 · Site reliability and incident response

Site reliability engineering (SRE) measures how well a service works for users. A service level indicator (SLI) is the measured good fraction. A service level objective (SLO) is the target. An error budget counts how many bad outcomes the target allows.

## Before you begin

Build on M26. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-observability` once while online to cache the monitoring services. Expect `[PASS] Observability tools ready`.

## Predict the result

The target is 99 percent within 250 milliseconds. Two of 100 reads were slow. Our policy freezes optional releases at zero remaining budget. What now?

1. Release because the alert cleared
2. Hold the optional release and record the overrun
3. Exclude the slow reads from the window

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Measure** · `98 / 100`

Count every completed practice read. Exactly two include the injected delay in a normal run.

**Budget** · `1 allowed − 2 slow`

The allowance is one slow request. A negative balance records how far the service exceeded it.

**Respond** · `Hold optional changes`

Record user impact, mitigate the delay, confirm recovery and assign a follow-up owner.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M27
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M27 --choice N
```

Expect evidence followed by `[PASS] Verified M27` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M27
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why can the alert clear while the budget stays exhausted?

Recovery changes the latest observation. It cannot rewrite the completed window. The exercise policy permits urgent repairs while optional releases wait.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Recalculate the budget for a 98 percent objective using the same observations.

## Act as incident lead

An alert tells you when to look. A service level objective tells you what reliability users should receive. This drill counts a completed task read as good if the proxy takes at most 250 milliseconds. The window contains exactly 100 completed reads. This latency measure excludes connection failures. A production policy would also need a way to count failed or timed-out attempts.

1. **Detect.** Record the alert, affected route and slow trace identifier.
2. **Assess impact.** Divide good reads by all reads. With 98 good reads out of 100, the measured indicator is 98 percent.
3. **Mitigate.** Compare the proxy and application logs, then the sibling spans. Verify that removing the artificial lookup delay reduces the measured duration.
4. **Confirm recovery.** Require both a healthy scrape and a cleared alert. Keep the original counts for the release decision.
5. **Communicate.** Give the release owner the remaining budget and a next action. Assign a follow-up owner to review the lookup and repeat the measurement.

## Write the incident update

For a 99 percent target and 100 requests, one slow request is allowed. Subtract the actual slow count. A balance of minus one means the allowance was exceeded by one request. Our exercise freezes optional changes when the balance reaches zero. Urgent mitigations can continue.

Write two sentences from your own run. Include the impact, evidence of recovery and the release decision. State when the team should review a new window. Opening another lab session creates an independent exercise and leaves the incident result in dashboard history.
