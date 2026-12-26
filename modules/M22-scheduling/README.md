# M22 · Scheduling and persistent storage

A scheduler matches a pod to a machine called a node. Labels describe each node. A selector restricts where a pod may run. A persistent volume claim asks for storage with a lifetime separate from a single pod.

## Before you begin

Build on M21. Use Bash on Linux. On macOS use a Linux virtual machine with Docker. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-cluster` once while online to cache the application and cluster tools. Expect `[PASS] Cluster tools ready`. The installer supports 64-bit Linux on x86 and Arm. These examples illustrate the private cluster. Run only the launcher commands on your machine.

## Predict the result

The pod stays Pending because no node matches training-pool=absent. How do you run it without discarding its data claim?

1. Remove the unnecessary selector
2. Delete the storage claim
3. Restart the same pending pod

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Diagnose** · `kubectl describe pod NAME`

The scheduler reports that no node matches the requested label.

**Schedule** · `kubectl get nodes --show-labels`

Compare the available labels and remove the unmatched restriction from the Deployment.

**Recover** · `cat /records/task`

After a replacement uses the same volume, read back the exact text through its mount.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M22
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M22 --choice N
```

Expect evidence followed by `[PASS] Verified M22` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M22
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Does this single-node exercise prove recovery after losing the node?

A volume can survive a pod restart on one node. Cross-node recovery requires a suitable storage backend and a separate test.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Compare a stopped pod with a deleted claim. Which action risks the data?

## Separate scheduling from storage

Compare `lab/claim.yaml` with `lab/deployment.yaml`. The first requests storage. The second asks for a node carrying a label that does not exist and mounts the claim at `/records`. The scheduler reports the mismatch before the process can start. Restarting the same pod leaves the constraint in place.

After repair, the exercise writes a task marker through the mount, removes the pod and reads the marker from the replacement. Compare the volume name before and after. This tests a new pod on the same node. The cluster owns the volume and deleting the cluster removes its data. For a durable application database see the M15 notebook.
