# M19 · Repeatable configuration with Ansible

Ansible runs a playbook, a list of configuration tasks, against machines named in an inventory. Idempotence means repeating a successful run leaves the target unchanged. Here each machine is an isolated Linux container.

## Before you begin

Build on M18. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-delivery` once while online to cache the application and delivery tools.

## Predict the result

Two hosts need the same release setting. Which approach prevents changes on a second run?

1. Append a setting every time
2. Declare the exact contents with the copy module
3. Configure only the first host

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Target** · `ansible-playbook -i inventory`

The inventory names web1 and web2. Each container runs locally for its own name.

**Apply** · `changed=1`

The copy task creates the missing configuration file on each host.

**Repeat** · `changed=0`

Compare both files and both run summaries. A skipped host would give incomplete evidence.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M19
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M19 --choice N
```

Expect evidence followed by `[PASS] Verified M19` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M19
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why can a successful command still break idempotence?

Inspect the resulting files and require two successful recaps with zero changes on the second pass.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Delete the configuration on one host. Predict each host’s next change count.

## Read the play recap

Open `lab/inventory` and `lab/site.yml`. Each name maps to a separate temporary Linux container. A local connection runs the playbook inside each container with the limit set to its own name. This avoids remote login credentials. The copy task writes one release setting with owner-only access.

Compare all four summary lines. Each host should change once, then report zero changes. A skipped alternative task is expected. An unreachable host or a nonzero failure count needs investigation.

## Combined release rehearsal

From the repository root run `(cd modules/M19-ansible && python3 ../../scripts/beginner.py --release)` in Bash after preparing the tools. Expect `[PASS] Delivery rehearsal`. The rehearsal hands the exact tested image identifier to the deployment step and passes the generated inventory to Ansible. Standalone lessons use their own inputs so you can retry in any order.
