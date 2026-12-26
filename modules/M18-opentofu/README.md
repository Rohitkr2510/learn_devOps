# M18 · Reproducible infrastructure with OpenTofu

Infrastructure as code means recording the desired environment in a file. OpenTofu uses Terraform-style configuration. Its state remembers what it managed last. A plan previews the difference between recorded and requested resources.

## Before you begin

Build on M17. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-delivery` once while online to cache the application and delivery tools.

## Predict the result

A temporary override reduced the inventory from two servers to one. How do you return to the declared inventory?

1. Apply the default configuration and plan again
2. Keep applying the one-server override
3. Only preview the repair

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Declare** · `replicas = 2`

Two local server names belong in the inventory. The exercise writes a file inside a container.

**Detect** · `tofu plan -detailed-exitcode`

After a one-server override, exit code 2 means a change is proposed. Code 1 signals an error.

**Converge** · `tofu apply`

Apply the saved repair plan. A fresh plan should exit with 0 and the inventory should contain both names.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M18
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M18 --choice N
```

Expect evidence followed by `[PASS] Verified M18` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M18
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why inspect the inventory as well as the plan?

The built-in resource tracks its inputs. It cannot observe every manual file edit. The lab checks actual file contents separately.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Edit the generated inventory after a clean plan. Which independent check detects that change?

## Inspect the managed resource

Open `lab/main.tf`. The replicas variable defaults to two. The built-in terraform_data resource runs a local command when it is created or replaced. That command writes one server name per line. Everything runs inside a temporary Docker container, so the inventory represents machines without renting any.

The lab applies an override of one replica and then plans against the original file. This models a change made through the tool. Editing the generated file directly would leave the tracked input unchanged. Compare the two names as well as the plan exit code. A plan with code 2 needs attention, while code 1 means the plan itself failed.
