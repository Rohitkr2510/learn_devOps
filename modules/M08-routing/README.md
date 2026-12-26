# M08 · Addresses, routes and ports

Internet Protocol (IP) addresses identify endpoints. A route selects a path. Transmission Control Protocol (TCP) connects two endpoints through ports. The Domain Name System (DNS) supplies addresses.

## Before you begin

Build on M07. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3. No network connection is needed for this exercise.

## Predict the result

The fixture has a working local route and listener but DNS returns a different address. What needs repair?

1. Name record
2. Default route
3. Port number

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Resolve** · `tasks → 192.0.2.9`

The training record points outside the expected local network.

**Route** · `127.0.0.1 → loopback`

Traffic to this address stays on the computer.

**Probe** · `TCP connect`

Direct success on the same port isolates the incorrect record.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M08
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M08 --choice N
```

Expect evidence followed by `[PASS] Verified M08` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M08
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

A correct local address immediately refuses a connection. What should you inspect next?

Compare a direct connection with the name-based result using the same port. Change one variable per probe.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Predict the result if the listener stops after name repair.
