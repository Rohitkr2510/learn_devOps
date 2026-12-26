# M05 · Service failures and logs

A service runs work for other programs. On Linux, systemd can supervise it and keep a journal of messages. This lab models a startup check with a child process and a private log.

## Before you begin

Build on M04. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3. No network connection is needed for this exercise.

## Predict the result

The journal says missing task directory. What should happen before restart?

1. Create the required directory
2. Clear the journal
3. Retry unchanged

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Inspect** · `systemctl --user status tasks`

A failed exit tells the supervisor startup failed. This is a sample unit.

**Diagnose** · `journalctl --user -u tasks`

The message identifies the missing directory. Our local file stands in for the system journal.

**Restart** · `systemctl --user restart tasks`

After repair the practice process exits successfully with ready.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M05
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M05 --choice N
```

Expect evidence followed by `[PASS] Verified M05` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M05
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why capture the first error before restarting?

A service manager can retry a process. The underlying dependency must also be available.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Preserve the first error across three restarts.
