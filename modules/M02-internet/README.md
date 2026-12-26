# M02 · From browser to service

The Domain Name System (DNS) maps names to addresses like a directory. A browser then connects to a numbered port where a service listens.

## Before you begin

Build on M01. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3. No network connection is needed for this exercise.

## Predict the result

Our offline directory returns 127.0.0.1 but the connection is refused. Which layer failed?

1. Service listener
2. Name lookup
3. Page layout

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Resolve** · `tasks.local → 127.0.0.1`

The sample directory points to this computer.

**Connect** · `connection refused`

The local test socket has no listener.

**Recover** · `listen → connect`

A fresh connection succeeds after the service starts.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M02
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M02 --choice N
```

Expect evidence followed by `[PASS] Verified M02` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M02
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

An unknown name fails before any connection. What should you check first?

Name resolution precedes a connection. The exercise uses a private directory so no external lookup occurs.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Compare a missing directory entry with a refused connection.
