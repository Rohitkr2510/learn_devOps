# M12 · Recovering Git changes

A Git branch points to a line of work. The local reference log (reflog) records where a pointer has been. A conflict asks you to reconcile overlapping edits.

## Before you begin

Build on M11. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, git. No network connection is needed for this exercise.

## Predict the result

One branch adds testing and a lost commit adds release. What should the final checklist contain?

1. Release only
2. Testing and release
3. Testing only

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Find** · `git reflog`

Locate the detached release change after switching branches.

**Recover** · `git branch rescue HASH`

Give the recovered commit a durable name.

**Merge** · `git merge rescue`

Resolve the same-line conflict by keeping both checklist steps and commit.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M12
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M12 --choice N
```

Expect evidence followed by `[PASS] Verified M12` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M12
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why create a branch promptly after recovery?

A named branch keeps the commit reachable. Inspect the final file even when Git reports a successful merge.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Prove both parent commits are ancestors of the merge.
