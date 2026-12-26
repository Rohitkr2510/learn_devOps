# M14 · Docker layers and users

A Docker image packages files in layers. A container runs a process from that package. Each copied build artifact can increase the download size.

## Before you begin

Build on M13. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-offline` once while online to cache the task image and Nginx.

## Predict the result

How do you shrink the task image while keeping its restricted user?

1. Leave build files out of the final stage
2. Copy all build files
3. Run the final process as root

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Build** · `COPY payload /payload`

A disposable build artifact makes the first image larger.

**Trim** · `FROM runtime`

Start again from the application base with only the required files.

**Inspect** · `id -u`

The running process should report 10001. Zero means root.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M14
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M14 --choice N
```

Expect evidence followed by `[PASS] Verified M14` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M14
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why can deleting a file in a later layer leave a large image?

Compare measured image sizes and run an identity check. These test separate properties.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Compare removing the artifact in another layer with excluding it entirely.
