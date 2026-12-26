# Foundation audit for Modules 01–04

Run date 2026-12-26. Scope includes the four published beginner labs, their reference files, local onboarding and the [module generator](../scripts/new_module.py). Use [local setup](03-setup-local.md) before reproducing the checks.

## Must fix

| Lesson and location | Problem found | Change and evidence |
| --- | --- | --- |
| [01 Backup verification](../modules/01-linux-and-shell/verify.sh) | Selecting the last archive could validate an older file. Cleanup removed the whole directory. | Read the path printed by this run. Include the process number in the filename. A separate personal file survived cleanup. |
| [02 Git practice](../modules/02-git-and-github/lab/git_practice.sh) | A rerun could delete an unrelated sandbox. | Mark the practice repository inside its Git directory. Cleanup refused an unmarked folder and preserved its file. Move older unmarked sandboxes aside before starting. |
| [03 Proxy verification](../modules/03-networking-and-web/verify.sh) | A busy port could direct tests at a different service. Ubuntu could pick up Windows Python. | Check both ports before starting, use the matching interpreter and isolate logs. Using the same port twice failed before the task requests. |
| [04 Docker verification](../modules/04-docker-and-containers/verify.sh) | Deleting task 1 could remove existing data. The exit handler could tear down the learner’s project. | Use separate projects and image tags. Both web labs now verify a unique title and returned identifier against the task list before deletion. Two runs deleted tasks 2 and 3 while task 1 survived. |

For Docker, deliberately occupying the test port produced a failure and log output before teardown. The seeded service remained reachable. Cleanup no longer requests deletion of volumes or unrelated services. Task data in the interactive app is still temporary and disappears when that app stops.

## Should fix

- [Start here](01-how-to-learn-here.md) now leads to local installation. The [root guide](../README.md) distinguishes the four runnable labs from planned material. Module 04 uses in-memory data.
- Each lesson links to verification, cleanup and troubleshooting. The generator rejects duplicate numbers, includes a reference guide and fails verification until an author adds real checks.
- A sample generated lesson failed with `[FAIL] No checks implemented yet. See troubleshooting.md.` as intended. Two cleanup passes succeeded.

## Hardware baseline

These observations describe one Windows Subsystem for Linux 2 (WSL2) Ubuntu environment with 12 logical processors, Python 3.14.4, Docker 29.10.2 and Compose 5.8.1. A gibibyte (GiB) is 1,024 mebibytes (MiB). The environment had 7,758 MiB of memory, 2,048 MiB of swap space and about 195 GiB free on the checkout drive.

| Proposed profile | Workload | Evidence and limits |
| --- | --- | --- |
| Lite, 4 gigabytes | Shell, Git and local networking | Modules 01–03 passed twice under a 4 GiB process group limit. The limit excludes the operating system. A physical 4 gigabyte laptop remains untested. |
| Standard, 8 gigabytes | All four beginner labs | Both lab and solution runs passed with 7.58 GiB visible to Ubuntu. After two task checks, Docker reported 36.83 MiB for FastAPI and 4.211 MiB for Nginx. These samples exclude the engine, build peaks and host applications. |
| Advanced, 16 gigabytes | Local clusters and selected monitoring services | Estimate pending the cluster and monitoring labs. |
| Full, 32 gigabytes | Combined production simulations | Estimate pending integrated workloads. |

No minimum processor count or free disk threshold was established. Image layers were already cached. For later sizing, sample memory during a cold build and record free disk before and after. Native macOS and Linux installation paths have not been tested here.

## Reproduce the checks

From the repository root in Bash, activate the environment created during local setup. A smoke test is a quick check that a complete lab runs. Use temporary copies so the checks leave your lesson files alone.

```bash
source app/.venv/bin/activate
python scripts/smoke_labs.py
python scripts/smoke_labs.py --solutions
```

Each command should print four lines ending in `verified twice and cleaned twice`. The Docker test also creates a separate seeded stack, checks two task cycles and removes it. Use `--skip-docker` for Modules 01–03.

To repeat the constrained test on Linux with a user session managed by systemd, run the following from the same shell.

```bash
systemd-run --user --scope -p MemoryMax=4G env PATH="$PATH" python scripts/smoke_labs.py --skip-docker
```

Expect three successful module summaries. For a Docker memory sample, start the interactive stack in [Module 04](../modules/04-docker-and-containers/README.md), run `docker stats --no-stream` and look for the two service rows. Finish with `bash cleanup.sh` from that module folder.

## Nice polish

Retest the guide on native macOS and Linux and capture cold-build measurements before publishing minimum hardware claims. The current app tests pass with one Starlette warning about the test client dependency.
