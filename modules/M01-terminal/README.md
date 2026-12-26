# M01 · Finding files in a terminal

A terminal takes typed commands. A path gives a file an address. Relative paths begin at your current folder. Moving a file changes that address.

## Before you begin

Build on M00. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3. No network connection is needed for this exercise.

## Predict the result

Recover incoming/task.txt as app/task.txt with its original text and no stray copy.

1. Copy it
2. Create an empty file
3. Move it

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Locate** · `find . -name task.txt`

The starting dot limits the search to this practice tree.

**Recover** · `mv incoming/task.txt app/`

Move the original into the existing app directory.

**Inspect** · `cat app/task.txt`

The expected text is ship lesson.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M01
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M01 --choice N
```

Expect evidence followed by `[PASS] Verified M01` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M01
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why can a second move fail?

Check the destination before retrying a move. A missing source can indicate earlier success.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Recover the file from a nested folder and check the original path is gone.
