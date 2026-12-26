# M06 · Bash backups and rotation

A Bash script repeats file operations in order. The lab simulates two scheduled runs back to back. Before writing the second log it renames the previous one to `run.log.1`, so you can compare both runs. A retention rule limits how many copies survive. A restore test compares recovered contents with a known original.

## Before you begin

Build on M05. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3. No network connection is needed for this exercise.

## Predict the result

Two scheduled runs follow an old backup. Keep the latest two and recover the first run. What should expire?

1. Newest run
2. Oldest backup
3. Both runs

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Save** · `cp task backup.1`

The first run stores version one.

**Rotate** · `cp task backup.2`

Version two arrives. Remove only the stale backup.

**Restore** · `cmp restored backup.1`

Silence and exit code zero mean the bytes match.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M06
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M06 --choice N
```

Expect evidence followed by `[PASS] Verified M06` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M06
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why restore an older version during a drill?

Counting backups cannot prove recovery. Check the restored content too.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Change the retention window to three runs and recover the middle copy.
