# M23 · Helm and GitOps recovery

GitOps uses versioned files to describe the intended system. Helm renders a chart into Kubernetes resources. Argo Continuous Delivery (Argo CD) compares the live deployment with Git and can repair a difference automatically.

## Before you begin

Build on M22. Use Bash on Linux. On macOS use a Linux virtual machine with Docker. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-cluster` once while online to cache the application and cluster tools. Expect `[PASS] Cluster tools ready`. The installer supports 64-bit Linux on x86 and Arm. These examples illustrate the private cluster. Run only the launcher commands on your machine.

## Predict the result

Someone sets an unavailable image on the live Deployment. Git still has a working version. Which action proves automatic drift recovery?

1. Commit the missing image to Git
2. Disable the controller
3. Keep Git unchanged and observe self-healing

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Render** · `helm template tasks chart`

The chart asks for two ready copies behind one Service.

**Break** · `kubectl set image deployment/tasks api=learn-devops-api:missing`

The new pod cannot use the unavailable image. Healthy copies continue receiving requests.

**Reconcile** · `Synced · Healthy`

Argo CD restores the chart image and the rollout completes against the same Git revision.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M23
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M23 --choice N
```

Expect evidence followed by `[PASS] Verified M23` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M23
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

What if the incorrect image is committed to Git?

Self-healing follows Git. A bad desired state requires a reviewed change or revert in the repository.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Explain how to recover a broken Git revision without fighting the reconciliation loop.

## Trace the source of truth

The local Git image contains a single commit with `lab/chart`. Open `values.yaml` for the replica count and image, then find those values in `templates/tasks.yaml`. The training project restricts deployment to the practice repository, namespace and resource kinds. Argo CD reads `application.yaml` and renders the chart through Helm.

The launcher changes only the running Deployment to use an unavailable image. With two healthy copies, the rolling update can keep serving requests while the new version fails. The controller sees that the live version differs from Git and restores the image. Compare the original Git revision, the ready replica count and successful health samples. Sampling can miss a short interruption between requests.

## Rebuild and compare

Verify M23 again. A different private cluster should converge on the same cached chart commit and pass the same probes. The exercise uses a read-only practice repository. For a faulty commit in a real project, restore the last working change through review and let the controller apply it. Direct edits to the running deployment may be overwritten.
