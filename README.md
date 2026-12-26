# learn_devOps

> Learn DevOps from **absolute zero to production-ready** by **building one real application**, breaking it safely, fixing it, and automating everything — for **\$0** on your own laptop or in the browser.

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/Rohitkr2510/learn_devOps)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Cloud Cost: $0 Local](https://img.shields.io/badge/Labs-%240%20Local--First-brightgreen.svg)](#how-it-works)

---

## Who Is This For?

- You have **zero DevOps experience** and want a clear, hands-on starting line.
- You prefer **building real things** over reading 100 pages of theory.
- You want to avoid surprise cloud bills — every lab defaults to **\$0 local tools** (Docker, Kind, LocalStack, GitHub Actions free tier).
- You want to learn modern **AI-assisted engineering workflows** safely alongside core DevOps fundamentals.

## How It Works

Instead of disconnected toy examples, you evolve **one tiny Python/FastAPI app** (a Task & Notes API) from Module 01 to Module 12:

```text
00 Start Here (Browser or Local Setup)
   -> 01 Linux & Shell       (run, inspect, log, and back up the app)
   -> 02 Git & GitHub        (branches, PRs, reviews, merge conflicts)
   -> 03 Networking & HTTP   (DNS, ports, curl, Nginx reverse proxy)
   -> 04 Docker & Compose    (multi-stage hardened container + database)
   -> 05 CI/CD               (GitHub Actions: lint, test, scan, publish)
   -> 06 Terraform (IaC)     (reproducible local infra with LocalStack)
   -> 07 Cloud Fundamentals  (IAM, VPC, storage, secrets — $0 emulated)
   -> 08 Kubernetes Basics   (Deployments, Services, Ingress on Kind)
   -> 09 Helm & GitOps       (Helm charts + Argo CD self-healing sync)
   -> 10 Observability & SRE (Prometheus, Grafana, Loki, OpenTelemetry)
   -> 11 DevSecOps           (Gitleaks, Trivy, SBOMs, image signing)
   -> 12 Capstone Platform   (full golden path + outage drill)
```

Every module uses the **exact same beginner-friendly folder structure**:

```text
modules/<number>-<topic>/
├── README.md           # Plain-English guide + diagram + copy-paste steps
├── slides.html         # Interactive animated slide deck (works offline!)
├── lab/                # Starter workspace where you build
├── solution/           # Working reference (peek only after trying!)
├── troubleshooting.md  # "Break It & Fix It" drills + common errors
├── verify.sh           # Automated pass/fail checker
└── cleanup.sh          # Removes everything you created (stays clean & $0)
```

## Quick Start (Zero Prior Knowledge)

### Option A: Zero Install in Your Browser (Fastest)

1. Click **Open in GitHub Codespaces** above (or go to **Code → Codespaces → Create codespace on main**).
2. Wait 1–2 minutes while the preconfigured environment installs all tools.
3. Open [00-start-here/01-how-to-learn-here.md](00-start-here/01-how-to-learn-here.md).

### Option B: On Your Computer

Follow [00-start-here/03-setup-local.md](00-start-here/03-setup-local.md) for Windows (WSL2), macOS, or Linux.

## Repository Quality & AI Workflow

This repository practices what it teaches:

- **Automated PR Checks:** Markdown lint, broken link check, ShellCheck, Hadolint, Gitleaks secret scan, and `SKILL.md` safety validation via GitHub Actions.
- **Automated PR Reviews:** Free open-source PR reviews via [CodeRabbit](.coderabbit.yaml), tuned to catch unexplained jargon, missing cleanup steps, and security issues.
- **Scheduled AI Content Reviewer (Phase 4):** Weekly `google-github-actions/run-gemini-cli` review agent opening focused Issues/PRs — never pushing straight to `main`.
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
