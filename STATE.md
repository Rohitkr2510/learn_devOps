# STATE.md

> Live snapshot of where the repository stands right now. Update this at the end of every work session so any human or AI assistant can pick up with zero lost context.

## Platform planning

[The 36-module roadmap](PLATFORM-ROADMAP.md) is documented. No expanded module has been certified yet. The existing Phase 4 work remains separate.

P01 foundation checks passed for Modules 01–04 in Ubuntu. The [audit](00-start-here/P01-audit.md) records repeat runs, safety checks and measured hardware limits. The advanced profiles remain estimates.

P02 is implemented for Modules 01–04. See the [local runner guide](00-start-here/06-local-runner.md). Eight runner tests passed in Ubuntu with Docker enabled. Concurrent proxy and Compose sessions survived a port conflict and a reset. A one-second Docker timeout returned 124 and left no test containers or networks. Native macOS remains untested.

P03 is implemented for the four published modules. Follow the [dashboard guide](00-start-here/07-dashboard.md). Chromium tests covered theme changes, section and slide resume, activity history and progress after reset. All four labs passed through the local learning service and were stopped. Windows with Ubuntu was tested. Native macOS remains untested.

P04 is implemented. The four modules now have 47 scored questions, 12 quiz levels and four simulations. The [Docker workshop](modules/04-docker-and-containers/workshop.md) includes three live labs, five simulated cases and one live recovery exam. All 15 runner and dashboard tests passed with Docker enabled. Chromium covered failed attempts, hints, retries and a successful exam with external browser requests blocked.

P05 adds M00–M15 alongside 01–04. The [beginner path](PLATFORM-ROADMAP.md) includes 48 questions, 16 simulations and 16 isolated exercises. Ubuntu verification covered both Nginx upstreams, a smaller restricted image and a PostgreSQL record recovered through the proxy after container recreation. The systemd journal, exhausted filesystem and name records use safe local models. Full release certification remains separate.

P06 adds [delivery and automation](00-start-here/06-local-runner.md) for M16–M19 with four simulations and 12 scored questions. The release drill runs inside Docker. OpenTofu manages a two-name local inventory and Ansible configures two isolated Linux containers. Run `./devops prepare-delivery` before using this path.

P07 adds [Cloud and Kubernetes](00-start-here/06-local-runner.md#cloud-and-kubernetes) for M20–M23 with four simulations and 12 quiz questions. M20 uses a loopback object store. M21–M23 use separate single-node Kind clusters. M23 installs Argo CD Core and deploys from a local read-only Git repository. Use `./devops prepare-cluster` before the cluster exercises.

P08 adds [Observability and reliability](00-start-here/06-local-runner.md#observe-a-slow-task) for M24–M27. The local exercise sends 100 reads through the task proxy, checks the alert lifecycle, matches two Loki records, compares child spans in Tempo and calculates the release budget. The four lessons add 12 questions, four simulations and a dashboard evidence panel. Prepare with `./devops prepare-observability` and inspect with `./devops observe`.

P09 adds [Security and recovery](00-start-here/06-local-runner.md#security-and-recovery) for M28–M31. Four lessons and 12 quiz questions cover image inventory, certificate rotation, streaming replication and application recovery. The end-to-end drill detected the synthetic marker, rejected the restricted reader twice and recovered three records after replaying one journal entry. Use `./devops prepare-recovery` before `./devops recovery-drill`.

P10 adds M32 and M33 with six quiz questions and [120 incident simulations](incidents/README.md). In Ubuntu on Windows the load test first exceeded 150 milliseconds at 40 requests per second. The worker saved six distinct results after redelivery. All 120 recovery and interruption checks passed. Live Docker INC-001 produced three 502 responses, recovered the original task and passed cleanup in both modes.

P11 adds [M34](modules/M34-platform/README.md), [M35](modules/M35-production/README.md), [36 scored exams](exams/README.md) and [five capstones](capstones/README.md). All five reference projects and all 36 live exam verifiers passed with reference answers on Ubuntu under Windows. The final three-replica rehearsal preserved three orders during rollback and blocked the faulty candidate on replay.

Next platform task is P12, covering offline distribution, disconnected installation and final checks. Keep Phase 4 automation independent and retain the planned Phase 5 lesson mapping to M16–M17.

## Current Phase

**Phase 3 Complete Locally (branch `feat/module-04-docker-containers`) — Beginner Track ready for PR #6 & tag `v0.1.0-beginner`!**

## What Exists Now

- Initial commit `35557e1` pushed to `main` on `https://github.com/Rohitkr2510/learn_devOps`
- PR #1 (`2edff1a`), PR #2 (FastAPI + CI tests), PR #3 (`a3f7ecd` Module 01 + race-condition fix), PR #4 (`03e25b1` Module 02), and PR #5 (`fb8e545` Module 03 + animated slides 01–03) — all merged cleanly with 6/6 CI green!
- WSL2 Ubuntu + Docker 29.10.2 + Docker Compose v5.8.1 verified working without `sudo` on the maintainer's laptop
- Module 04 (`modules/04-docker-and-containers/`) + root `.dockerignore` verified in WSL2 Ubuntu: **11/11 `[PASS]`**, `learn-devops-api:mod04` `48.9 MB` content / `202 MB` disk (`uid=999`, `2.2s` cached rebuild), `cleanup.sh` idempotent across 2 runs (2026-12-26)

## Immediate Next Actions

1. **You (2 min):** Commit and push `feat/module-04-docker-containers`, open **PR #6** (watch **Hadolint** wake up for the first time in CI!), and merge to `main`.
2. **Together:** Tag **`v0.1.0-beginner`**!
3. **Next:** **Phase 4** — add `google-github-actions/run-gemini-cli` weekly review agent + `lab-smoke-test.yml`!

## Deferred Until Phase 4

- `.github/workflows/ai-content-reviewer.yml` (`google-github-actions/run-gemini-cli` with `GEMINI_API_KEY`)
- `.github/workflows/lab-smoke-test.yml` (once `app/` and Module 01 exist)

## Blockers

- GitHub CLI (`gh`) is not installed locally (PR creation and GitHub-side settings use the web UI until `gh` is installed).
- Dependabot `devcontainers` failed on `ghcr.io/devcontainers/features/docker-in-docker:2` (`unknown_error`); upgraded to `:4` (`4.1.4` latest) on `fix/ci-markdownlint-and-state` — re-verify Dependabot after merging to `main`.
Kubernetes Mastery track added on branch `feat/kubernetes-mastery` under `modules/kubernetes-mastery/` (23 lessons, capstone Helm chart, 120-question interview bank). Static verification passed (YAML parse, kubeconform, helm lint/template); live Kind run still required on a Docker machine. Not pushed; awaiting Rohit approval.
