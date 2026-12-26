# M03 · From change to recovery

DevOps connects development and operations. A commit records a change. A test checks its behaviour before release. A health check observes it after release.

## Before you begin

Build on M02. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, git. No network connection is needed for this exercise.

## Predict the result

A new release compiles but returns broken. How do you restore service?

1. Keep retrying the same build
2. Restore the last healthy revision
3. Delete the history

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Record** · `git commit`

Save a known working version of the task check.

**Release** · `python3 check.py`

A valid program can still print the wrong result.

**Recover** · `git restore --source=HEAD~1 check.py`

Recover the previous file inside the disposable repository and expect healthy.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M03
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M03 --choice N
```

Expect evidence followed by `[PASS] Verified M03` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M03
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why keep a health probe after a successful build?

A rollback restores service. Preserve the failed revision for diagnosis and add a regression test.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Add a test that rejects broken before release.
