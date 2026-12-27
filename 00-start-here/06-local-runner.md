# Run a local lab with ./devops

The command-line interface (CLI) is a Python program that prepares a disposable copy of one lesson. A **session** is that copy plus any services it starts. You can practice in the copy without editing your original lesson.

Use Bash in the repository root on Linux or macOS. On Windows, open Ubuntu under Windows Subsystem for Linux 2 (WSL2). PowerShell users can enter Ubuntu with `wsl -d Ubuntu` and then open the clone in Bash. The launcher needs Python 3.12 or newer. Follow [local setup](03-setup-local.md) for system tools.

## Check your computer

```bash
./devops modules
./devops doctor
```

The first four entries should look like this. The expanded path continues from M00 to M35.

```text
01  Linux and shell  (30s)
02  Git and GitHub  (45s)
03  Networking and the web  (45s)
04  Docker and containers  (300s)
```

Doctor reports the Python version, logical processors, memory and free session storage in gibibytes (GiB). It checks tools and probes preferred ports on your computer. A port is a numbered entry point for a network service. A busy port produces an alternate suggestion. The actual number is chosen at startup.

Expect one result per lab. For example, `[PASS] 01 Linux and shell` means you can start Module 01. Doctor exits with code 1 if any module lacks a dependency. You can still run the ones that passed.

Before Module 03, install the Python dependencies once if doctor reports them missing.

```bash
./devops setup
./devops doctor
```

Expect `[PASS] Installed app dependencies in` followed by a private environment path. This downloads packages listed in the app requirements. Install Python with virtual environment support and pip first. Setup leaves system packages, Git, Docker and your existing app environment alone. Module 04 requires a running Docker engine with the Compose plugin. The first build needs network access.

## Complete your first session

```bash
./devops lab start 01
./devops lab status
./devops lab verify 01
```

Expect a log summary with `Total requests: 18`, a backup path and a session directory. Verification ends with `[PASS] Verified 01 in default`. Open the printed directory in your editor to inspect the files. Keep issuing launcher commands from the original repository root.

Try changing a response code in the session copy of `lab/sample_app.log`. Run verification again and read the failed count. Then restore the lesson.

```bash
./devops lab reset
./devops lab verify
./devops stop
./devops stop
```

Reset discards this session’s edits and tasks, then starts a fresh copy from the checkout. Save anything you want to keep elsewhere first. The verification should pass again. The first stop prints `[PASS] Removed session default`. The second prints `Nothing to clean up.` Both `lab cleanup` and `lab stop` do the same as `stop`.

## Run two labs together

```bash
./devops lab start 03 --session web
./devops lab start 04 --session containers
./devops lab verify 03 --session web
./devops lab verify 04 --session containers
```

Both labs prefer port 18080. Expect two different local proxy addresses and an `[INFO]` line if the preferred port was occupied. Open each printed health address in a browser. Both should show `{"status":"ok"}`. Use `./devops lab status --session web` to find the address again.

```bash
./devops stop --session web
./devops stop --session containers
```

Expect one removal message for each name. A session holds one module at a time. Use lowercase letters, digits and hyphens, starting with a letter or digit. Omitting the name always selects `default`.

| Lab | Start | Verify |
| --- | --- | --- |
| 01 | Analyze logs and back up app source | Check response counts and archive contents |
| 02 | Create a disposable practice Git repository | Check your current notes and history without recreating them |
| 03 | Start FastAPI and a Python proxy on local ports | Check the live service, then run the outage drill on a temporary pair of ports |
| 04 | Build and start a unique Docker Compose project | Check the live project and delete only the task created by verification |

## Limits and recovery

- Sessions live under `~/.local/state/learn-devops/` by default, separated by checkout path. Setting `XDG_STATE_HOME` changes the storage base. Stop your sessions before moving a clone or changing this setting.
- Each module’s `module.yaml` uses the JavaScript Object Notation (JSON) subset of YAML (YAML Ain’t Markup Language). It declares tools, preferred ports, memory in mebibytes (MiB), processor time and command timeout. The module list shows the timeout per command.
- Linux lab scripts get 512 MiB of address space and 60 seconds of processor time per process. On macOS the runner applies the processor limit only. Module 03 stops its live proxy after one hour. Run reset to restart it.
- Each running Docker service gets one processor, 512 MiB and a maximum of 128 processes. These limits exclude image builds and the host Docker client. Docker sessions remain active until stopped. Use trusted lesson files. Separate working directories and process limits do not sandbox arbitrary shell code.
- To shorten a verification run, use `./devops lab verify --timeout 10`. A timeout returns code 124. Failed startup triggers cleanup. Failed verification leaves the session available for debugging. If Docker is stopped, restart it and retry cleanup.
- If an address changes or the live service stops, check `lab status` and reset the selected session. A reset can recover from a broken editable Compose file. If a folder is unrecognized, the runner refuses to delete it. Inspect the folder before taking further action.

## Maintainer checks

From the root, use a Python environment with the app dependencies installed, as in [local setup](03-setup-local.md).

```bash
python -m unittest discover -s tests -v
TEST_DOCKER=1 python -m unittest discover -s tests -v
```

The first run skips the Docker checks. Before the second, run `./devops prepare-offline` with Docker running. Expect `[PASS] Offline images ready`. The full suite should report 15 passing tests. It includes two concurrent sessions, a deliberate startup timeout and recovery from a broken Compose file.

## Rehearse a release locally

Use Bash from the repository root on Linux or macOS. On Windows use Ubuntu in Windows Subsystem for Linux. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-delivery` with internet access. Look for `[PASS] Delivery tools ready`. This caches OpenTofu, Ansible, PostgreSQL and the practice application. Run it again after a base application update or if Docker removes the cached images.

For independent practice use `./devops lab start M16` and read the three choices. Run `./devops lab verify M16 --choice N` with your chosen number in place of N. Look for `[PASS] Verified M16` or a retry hint. Run `./devops lab stop M16` to remove that session. Repeat for M17, M18 and M19.

To see the complete handoff in one temporary project, run the following from the repository root.

```bash
(cd modules/M19-ansible && python3 ../../scripts/beginner.py --release)
```

Expect matching image identifiers on the Promoted and Deploying lines. The recovered task must match the saved record. A second OpenTofu plan exits with 0. Both Ansible hosts report `changed=0` on their second run. Look for `[PASS] Delivery rehearsal`. The isolated database, images built for the exercise, containers and local state are removed when the drill finishes normally. Prepared tool images stay cached. This demonstration leaves dashboard progress unchanged.

## Cloud and Kubernetes

M20 needs Python and Bash. It opens a temporary loopback port on your computer. From the repository root run `./devops lab start M20`. Expect three policies. Use `./devops lab verify M20 --choice N` with a number from 1 to 3. A successful check prints `reader 200` and `guest 403`. Run `./devops lab stop M20` to remove the session.

### Prepare M21 through M23

Use a 64-bit Linux environment on x86 or Arm. On Windows use Ubuntu under Windows Subsystem for Linux 2 (WSL2) with Docker integration. For macOS use a Linux virtual machine with Docker inside it. The installer downloads Linux binaries. Allow several gigabytes of free disk space. The test machine gave Linux about 7.6 gibibytes of memory. This is a test configuration, not a measured minimum.

Use Bash with Python 3.12 or newer, curl and Docker with Compose. Run these commands from the repository root while online.

```bash
./devops doctor
./devops prepare-cluster
```

Look for the checks for M21 through M23 and then `[PASS] Cluster tools ready`. The first preparation downloads Kubernetes in Docker (Kind), the Kubernetes command-line tool kubectl, Argo Continuous Delivery (Argo CD) Core and container images. The launcher compares downloaded tool and manifest checksums with pinned values. It builds the task service and packages only the practice Helm chart in a read-only Git server. Repeat preparation after changing that chart, updating the application or clearing Docker images.

### Verify a cluster exercise

Run `./devops lab start M21` and read the choices. Replace N in `./devops lab verify M21 --choice N` with your prediction. Verification creates a disposable single-node cluster. Expect the original pod identifier, a different ready replacement and `Service healthy`. Use `./devops lab stop M21` to remove the workspace. Repeat for M22 and M23. The dashboard uses the same launcher. Each verification starts from scratch and can take several minutes. Run one exercise at a time on a smaller machine.

Kind runs a privileged Docker node. Use a personal practice environment. Each session gets a unique cluster name and temporary Kubernetes configuration. The launcher passes the configuration explicitly. No action requires switching your normal cluster context. Examine the example kubectl commands in the slides as illustrations. Run the launcher commands above to keep changes inside the lab.

The normal exit path deletes the practice cluster even after an incorrect choice. After an interruption use the same session's Stop control or `./devops lab stop M21` with the appropriate module number. Docker keeps prepared images and the launcher keeps its tools under `$XDG_CACHE_HOME/learn-devops/p07` or `~/.cache/learn-devops/p07` when the variable is unset.

## Observe a slow task

Use Bash from the repository root with Docker and Compose 2.23.1 or newer. On Windows open Ubuntu under Windows Subsystem for Linux. Start Docker first. This exercise uses seven containers and needs no hosted monitoring account. Run one exercise at a time if your computer is low on memory.

```bash
./devops prepare-observability
```

Allow several minutes for the first download. Expect `[PASS] Observability tools ready`. This caches the images and builds a separate instrumented copy of the task application. Repeat after changing the instrumentation or clearing Docker images.

```bash
./devops observe
```

Open the printed local address. Give Grafana a moment to start and reload if necessary. Look for **Task service incident**. The top panels show the latest slow read and cumulative reads grouped by outcome. The lower panel shows events from both services. The practice launcher binds Grafana to a random port on 127.0.0.1 with anonymous viewing. Keep this dashboard local and use practice data only.

In the terminal look for `SlowTask firing`, then `SlowTask cleared`. Copy the first trace identifier and compare the two durations in the output. The exercise measures 100 reads. On a typical run two exceed 250 milliseconds, leaving 98 percent within the target. Other delays on your computer can affect the measurements. Press Enter when finished to remove the temporary stack and its data. The prepared images remain available.

### Practice one decision

Start with `./devops lab start M24` and read the three choices. Replace N in `./devops lab verify M24 --choice N` with your answer. Expect the incident report followed by `[PASS] Verified M24` or a retry hint. Use `./devops lab stop M24` to close the session. Substitute M25, M26 or M27 for the other exercises.

Each verification runs a fresh incident inside an isolated Compose network without publishing a browser port. To compare signals, use the same run's report. Trace identifiers differ between runs. Start the dashboard to record progress. If startup fails, check Docker resources and rerun preparation. If you interrupt verification, stop the same session before starting another.

## Security and recovery

Use Bash at the repository root with Python 3.12 or newer and Docker running. On Windows use Ubuntu in Windows Subsystem for Linux. Start Docker Desktop with Ubuntu integration. On macOS or Linux open Bash. Keep these exercises on a local practice machine. They require no cloud login, personal keys or existing database.

### Prepare the tools once

```bash
./devops prepare-recovery
```

Expect `[PASS] Recovery tools ready`. The first run downloads OpenBao, Trivy and PostgreSQL and builds the task image with its database client. Run preparation again after changing the application or clearing the Docker cache. The experiments use local images, isolated networks and disposable data. OpenBao runs in development mode for this exercise only.

### Verify one prediction

Run `./devops lab start M28`. Expect three choices and a workspace path. Replace N in `./devops lab verify M28 --choice N` with your prediction. A successful attempt shows `Blocked synthetic secret`, the library count and `[PASS] Verified M28`. Use `./devops lab stop M28` to remove that session. The same commands work with M29, M30 or M31. After an interruption, stop the same named session to clean up remaining labeled resources.

### Rehearse a complete recovery

```bash
./devops recovery-drill
```

Look for `[PASS] Recovery rehearsal` and the printed reports directory. The command works from the repository root and creates a new project for each run. It exercises the repaired image and uses only generated test identities. The certificate drill checks issuance and revocation in OpenBao. The database drill independently tests a replacement login. No certificate is installed on your machine.

| Evidence | What to look for |
| --- | --- |
| Image inventory | The marker is rejected before a clean rebuild. Open `inventory.cdx.json` to inspect the CycloneDX software bill of materials. |
| Access control | The reader receives a forbidden response twice. The first certificate is revoked and the replacement remains active. |
| Database restore | A standby follows a new write. A separate database restored from the archive matches every row. |
| Application recovery | The snapshot is one row short. Replaying the confirmed journal entry recovers the final row. |

Open `recovery.json` in the printed folder. Expect `verified_rows` of 3, `missing_after_restore` of 1 and `unrecovered` of 0. The elapsed time varies with your computer. The timer starts before practice containers are removed and ends after checking the rebuilt service. These measurements cover a small local exercise. They do not predict a production outage duration.

The rehearsal deletes the temporary archive, practice databases and journal on normal exit. It keeps the two reports and the prepared tool images. The reports contain inventory metadata and recovery evidence. They do not include issued private keys or database passwords. Dashboard progress is tracked separately.

## Performance and chaos

After setup run `./devops lab start M32`. Expect three choices. Run `./devops lab verify M32 --choice N` with your number for N. Look for the first breach and a planning rate. Run `./devops lab stop M32` and expect session removal. Repeat with M33 to check pending and completed tasks. Continue with M34 for isolated deployments and M35 for rollback under traffic. Try the [incident terminal](../incidents/README.md), [independent exams](../exams/README.md) and [capstone commands](../capstones/README.md).
