# M11 · Python health monitoring

A monitor makes a bounded request and reports an exit code to automation. Zero signals success. A timeout keeps a stalled service from blocking the next check.

## Before you begin

Build on M10. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3. No network connection is needed for this exercise.

## Predict the result

A slow probe times out, then a second probe succeeds. Which exit codes let automation notice recovery?

1. 1 then 0
2. 0 then 0
3. 1 then 1

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Wait** · `socket timeout`

A local listener delays its reply past the deadline.

**Signal** · `exit 1`

Automation can detect failure without parsing a sentence.

**Retry** · `exit 0`

A fresh probe receives ready before its deadline.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M11
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M11 --choice N
```

Expect evidence followed by `[PASS] Verified M11` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M11
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

What happens when a monitor always returns zero?

Report each outcome independently so an alert can open and close.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Test a reply that arrives just beyond the deadline.
