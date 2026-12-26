# M09 · Secure browser connections

Hypertext Transfer Protocol (HTTP) carries web requests. Its secure form (HTTPS) uses Transport Layer Security (TLS) to encrypt traffic and check identity. A trusted certificate must also cover the requested name.

## Before you begin

Build on M08. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, openssl. No network connection is needed for this exercise.

## Predict the result

A trusted practice certificate covers localhost only. Which name will pass identity checks?

1. tasks.invalid
2. localhost
3. example.invalid

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Issue** · `subjectAltName=DNS:localhost`

A temporary certificate lists the local host name.

**Reject** · `tasks.invalid`

The name differs even though the issuer is trusted.

**Verify** · `localhost`

Repeat the encrypted handshake with the matching name and full checks enabled.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M09
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M09 --choice N
```

Expect evidence followed by `[PASS] Verified M09` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M09
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

You must keep a new service name. What is the durable fix?

Trust and matching names are separate checks. A correct issuer alone cannot fix a name mismatch.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Explain how to add another trusted name without bypassing verification.
