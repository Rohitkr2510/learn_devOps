# M04 · Linux file permissions

Linux separates the owner, group and everyone else. A permission digit adds read (4), write (2) and execute (1). Three digits describe those groups in order.

## Before you begin

Build on M03. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3. No network connection is needed for this exercise.

## Predict the result

The owner needs read and write access to a private task file. Which mode grants exactly that?

1. 644
2. 400
3. 600

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Inspect** · `ls -l task`

No read bit means ordinary access can fail.

**Repair** · `chmod 600 task`

Only the owner gets read and write.

**Confirm** · `ls -l task`

Expect -rw------- at the start of the row.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M04
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M04 --choice N
```

Expect evidence followed by `[PASS] Verified M04` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M04
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why is 644 too broad for a private export?

A successful read alone cannot prove privacy. Inspect every permission group.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Compare modes 600 and 640 for a shared group.
