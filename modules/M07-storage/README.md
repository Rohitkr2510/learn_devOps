# M07 · When a disk looks empty

A filesystem tracks bytes and file records called inodes. Many tiny files can exhaust records long before the disk fills.

## Before you begin

Build on M06. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3. No network connection is needed for this exercise.

## Predict the result

A sample volume has 8 gigabytes available and zero free inodes. Which repair frees records?

1. Extend the same file
2. Restart the app
3. Archive many tiny files and remove verified originals

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Measure** · `df -h .`

Check available bytes on the affected filesystem.

**Compare** · `df -i .`

The sample shows no available file records.

**Recover** · `100 files → 1 archive`

After confirming the archive, removing originals releases records.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M07
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M07 --choice N
```

Expect evidence followed by `[PASS] Verified M07` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M07
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why might truncating a large file fail to help?

A directory entry still points at the existing file after truncation. Check both limits before choosing a repair.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Design a recovery when even a new archive cannot fit locally.
