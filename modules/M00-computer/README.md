# M00 · Inside a computer

The processor runs instructions. Working memory holds live data while storage keeps files after power loss. A process is one running program.

## Before you begin

Start here. No earlier lesson is required. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, ps. No network connection is needed for this exercise.

## Predict the result

The task app feels slow. Which sample can identify a busy process and measure headroom?

1. Disk size alone
2. Process load, available memory and free space
3. Process count alone

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Sample** · `ps -eo pid,pcpu,comm`

Each row pairs a process number with its average processor use and name.

**Compare** · `free -h`

Available memory estimates what another program can use without swapping.

**Record** · `df -h .`

Free space applies to the disk holding the current folder.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M00
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M00 --choice N
```

Expect evidence followed by `[PASS] Verified M00` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M00
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why repeat a process sample?

Averages hide short bursts. Record the time and repeat before stopping anything.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Explain why two samples taken a minute apart might rank different processes first.
