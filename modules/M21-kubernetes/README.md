# M21 · Kubernetes fundamentals

Kubernetes runs containers in units called pods. A Deployment declares how many copies should be ready. Its controller works to restore that count. A Service gives clients one address for the ready pods.

## Before you begin

Build on M20. Use Bash on Linux. On macOS use a Linux virtual machine with Docker. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-cluster` once while online to cache the application and cluster tools. Expect `[PASS] Cluster tools ready`. The installer supports 64-bit Linux on x86 and Arm. These examples illustrate the private cluster. Run only the launcher commands on your machine.

## Predict the result

One replica should be running. Which action demonstrates automatic replacement while keeping the desired count at one?

1. Delete the Deployment
2. Delete just the managed pod
3. Scale the Deployment to zero

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Declare** · `kubectl get deployment tasks`

One replica tells the controller to maintain one working copy.

**Interrupt** · `kubectl delete pod NAME`

Kubernetes creates another pod after the first one disappears.

**Verify** · `kubectl get pods`

Compare the new unique identifier and wait for readiness before probing the Service.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M21
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M21 --choice N
```

Expect evidence followed by `[PASS] Verified M21` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M21
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why check the Service after replacement?

A different pod identifier proves replacement. A successful request verifies that the Service can reach the new application.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Scale to two replicas and record whether a probe succeeds during replacement.

## What makes the replacement ready?

In `lab/deployment.yaml`, find `replicas: 1` and the readiness probe. The probe asks the task application for `/health`. The controller maintains the replica count and the Service routes traffic to a ready pod. Those are different jobs.

After verification, compare the two identifiers. A matching application name can hide the fact that the old process is gone. The new identifier and a successful health request together demonstrate recovery. One replica can leave a gap in service during replacement. The M23 exercise uses two copies to explore that risk.
