# M20 · Cloud architecture and access

A storage bucket groups objects under names. A network request carries a credential that identifies the caller. A policy decides which actions that identity may perform. This local model gives two callers different credentials.

## Before you begin

Build on M19. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3. No network connection is needed for this exercise.

## Predict the result

The reader needs the task archive. A guest on the same network must receive no bytes. Which read policy fits?

1. Allow both callers
2. Deny both callers
3. Grant the reader alone

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Store** · `tasks/task.json`

The practice bucket keeps a single task file in temporary storage.

**Request** · `GET /tasks/task.json`

Each client asks the same local server to read the same object with its own temporary credential.

**Authorize** · `reader 200 · guest 403`

The reader receives the original bytes. The forbidden response contains no file data.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M20
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M20 --choice N
```

Expect evidence followed by `[PASS] Verified M20` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M20
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why test a forbidden read as well as a successful one?

Reachability and permission are separate. Compare both status and body for each identity.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Add an unknown identity and specify the expected response.

## Follow a request

The client sends a web read request called GET. It connects to a temporary port on 127.0.0.1, the address for this machine. A response code of 200 means the read succeeded. A 403 means the server received the request but refused access.

Open `lab/run.py` and trace the two generated credentials to the policy check. The same file and address are used twice. Keeping those inputs constant helps isolate what the policy changed. The exercise models one read permission. Real cloud platforms also evaluate roles, resource rules and other conditions. No real cloud credentials belong in this exercise.
