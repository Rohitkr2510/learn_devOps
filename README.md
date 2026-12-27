# learn_devOps

> Learn DevOps from **absolute zero to production-ready** by **building one real application**, breaking it safely, fixing it, and automating everything — for **\$0** on your own laptop or in the browser.

## Start on your computer

1. Follow the [local installation guide](00-start-here/03-setup-local.md) for Windows, macOS or Linux.
2. Start with [M00](modules/M00-computer/README.md) in the [16-module path](PLATFORM-ROADMAP.md). If you are following the original series, continue at [Module 01](modules/01-linux-and-shell/README.md).
3. Run the checks in each lesson, compare the output and clean up before moving on.

Both paths run locally without a cloud account or paid subscription. [Browser setup](00-start-here/02-setup-codespaces.md) is optional and subject to account limits.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Cloud Cost: $0 Local](https://img.shields.io/badge/Labs-%240%20Local--First-brightgreen.svg)](#how-it-works)

---

## Open the learning dashboard

Follow [dashboard setup](00-start-here/07-dashboard.md) once to install dependencies and build the interface. From the repository root in Bash, start it with:

```bash
./devops start
```

Open `http://127.0.0.1:8765` when the terminal prints that address. Read the lessons, explore the animated slides and verify a lab. The dashboard saves your place on this computer.

## Practice and test your understanding

The beginner path leads to a [task notebook](modules/M15-compose/README.md) served by Nginx, FastAPI and PostgreSQL. Choose **Original labs** for the earlier lessons and the Docker workshop. Each published module has an animated simulation and three quiz levels with hints, explanations and unlimited retries. The [Docker workshop](modules/04-docker-and-containers/workshop.md) adds three live exercises, five simulated incidents and an independent practical exam. Run `./devops prepare-offline` while connected to cache Docker images. Look for `[PASS] Offline images ready`.

## Deliver the application

Choose **Delivery and automation** after M15. [M16](modules/M16-integration/README.md) tests a candidate image and [M17](modules/M17-rollback/README.md) restores a working release. [M18](modules/M18-opentofu/README.md) creates the inventory used by [M19](modules/M19-ansible/README.md) in the combined rehearsal. All work runs locally in Docker. No cloud credentials are needed.

From the repository root in Bash, run `./devops prepare-delivery` once while connected. Expect `[PASS] Delivery tools ready`. On Windows use Ubuntu in Windows Subsystem for Linux (WSL). Follow the [runner guide](00-start-here/06-local-runner.md) for the full rehearsal.

## Cloud and Kubernetes

Start with [M20 access control](modules/M20-cloud/README.md). Its local storage simulator runs with Python. Continue to [M21 pod recovery](modules/M21-kubernetes/README.md), [M22 scheduling and storage](modules/M22-scheduling/README.md) and [M23 Helm and GitOps](modules/M23-gitops/README.md). The dashboard groups them under **Cloud and Kubernetes**.

Follow the [cluster setup guide](00-start-here/06-local-runner.md#cloud-and-kubernetes) before M21. The last three exercises create private Kubernetes clusters in Docker and remove them after verification. No hosted cluster, payment details or cloud account are required.

## Investigate a slow task

In **Observability and reliability**, follow one incident through [M24 metrics](modules/M24-metrics/README.md), [M25 centralized logs](modules/M25-logging/README.md), [M26 traces](modules/M26-tracing/README.md) and [M27 incident response](modules/M27-reliability/README.md). Compare a request before and after recovery. Decide whether the team can safely ship another optional change.

Use the [monitoring setup guide](00-start-here/06-local-runner.md#observe-a-slow-task) to open the local Grafana dashboard. The exercise runs separately from the Kubernetes path. Docker is sufficient for the monitoring services.

## Secure and recover the task service

Complete [M34 platform engineering](modules/M34-platform/README.md) and the [M35 production rehearsal](capstones/M35/README.md). Open **Exams** for [36 independent examinations](exams/README.md) and try the [five capstone projects](capstones/README.md).

Choose **Performance and chaos** to [measure capacity](modules/M32-performance/README.md) and [interrupt a worker](modules/M33-chaos/README.md). Open **Incidents** to [practice 120 simulations](incidents/README.md) or rehearse a live Docker outage from Bash.

Choose **Security and recovery** to [inspect an image](modules/M28-supply-chain/README.md), [rotate a practice certificate](modules/M29-identity/README.md), [test a PostgreSQL restore](modules/M30-database/README.md) and [recover after deletion](modules/M31-disaster-recovery/README.md).

For a single end-to-end exercise, follow the [recovery rehearsal](00-start-here/06-local-runner.md#security-and-recovery). It uses the repaired task image, disposable identities and temporary databases. It saves a component inventory and recovery results on your computer.

## Try the local lab runner

In Bash from the repository root, use Python 3.12 or newer. On Windows, run these commands in Ubuntu under Windows Subsystem for Linux 2 (WSL2).

```bash
./devops modules
./devops doctor
./devops lab start 01
./devops lab verify 01
./devops stop
```

Look for `[PASS] Verified 01 in default` followed by `[PASS] Removed session default`. Doctor may flag missing tools for later labs. You can start any lab that passes its checks. See the [local runner guide](00-start-here/06-local-runner.md) for setup, multiple sessions, limits and reset.

## Who Is This For?

- You have **zero DevOps experience** and want a clear, hands-on starting line.
- You prefer **building real things** over reading 100 pages of theory.
- You want to avoid surprise cloud bills — every lab defaults to **\$0 local tools** (Docker, Kind, LocalStack, GitHub Actions free tier).
- You want to learn modern **artificial intelligence (AI) assisted engineering workflows** safely alongside core DevOps fundamentals.

## How It Works

Use one Python application built with FastAPI to learn development and operations (DevOps). The app lets you create and delete tasks. Its data resets on restart.

| Available lesson | What you will try |
| --- | --- |
| [01 Linux and shell](modules/01-linux-and-shell/README.md) | Count errors in a log and back up the app |
| [02 Git and GitHub](modules/02-git-and-github/README.md) | Resolve a conflict and undo a change in a local practice repository |
| [03 Networking and the web](modules/03-networking-and-web/README.md) | Follow a request through a proxy and diagnose a stopped service |
| [04 Docker and Compose](modules/04-docker-and-containers/README.md) | Build the app image and reach it through Nginx |

**Planned** — Original Modules 05–12 and the [36-module learning path](PLATFORM-ROADMAP.md) cover delivery, cloud simulation, Kubernetes, reliability and recovery. The new path uses M-prefixed numbers. Keep using the existing folders for the lessons above.

Every module uses the **exact same beginner-friendly folder structure**:

```text
modules/<number>-<topic>/
├── README.md           # Plain-English guide + diagram + copy-paste steps
├── slides.html         # Interactive animated slide deck (works offline!)
├── lab/                # Starter workspace where you build
├── solution/           # Working reference (peek only after trying!)
├── troubleshooting.md  # "Break It & Fix It" drills + common errors
├── verify.sh           # Automated pass/fail checker
└── cleanup.sh          # Removes the lab resources described in the lesson
```

## Repository Quality & AI Workflow

This repository practices what it teaches:

- **Automated PR Checks:** Markdown lint, broken link check, ShellCheck, Hadolint, Gitleaks secret scan, and `SKILL.md` safety validation via GitHub Actions.
- **Automated PR Reviews:** Free open-source PR reviews via [CodeRabbit](.coderabbit.yaml), tuned to catch unexplained jargon, missing cleanup steps, and security issues.
- **Planned optional AI content reviewer (Phase 4):** Weekly `google-github-actions/run-gemini-cli` review agent opening focused Issues/PRs — never pushing straight to `main`.
- **Curated Agent Skills:** Safe, pinned `SKILL.md` workflows and discovery index in [skills/README.md](skills/README.md) — covering Superpowers, GSD patterns, DevOps skills, and Awesome Skills without bundling unvetted third-party scripts.

## Key Documents

| File | Purpose |
| :--- | :--- |
| [00-start-here/](00-start-here/01-how-to-learn-here.md) | Zero-knowledge onboarding, setup, and AI tutor prompts |
| [ROADMAP.md](ROADMAP.md) | Milestone progress tracker (Phase 0 to Phase 7) |
| [STATE.md](STATE.md) | Current status and exact next step |
| [GLOSSARY.md](GLOSSARY.md) | Every DevOps acronym explained in one plain sentence |
| [AGENTS.md](AGENTS.md) | Rules followed by AI coding and review agents |
| [skills/README.md](skills/README.md) | Curated Agent Skills, Superpowers, GSD, and Awesome Index |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to fix a typo, improve a lab, or add a module |
| [SECURITY.md](SECURITY.md) | Secret hygiene and vulnerability reporting |

## License

Code and scripts are released under the [MIT License](LICENSE). Third-party references are documented in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
