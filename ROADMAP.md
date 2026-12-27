# ROADMAP.md

Milestone tracker (GSD-style persistent roadmap) for `learn_devOps`.

## Zero to Production expansion

[Open the 36-module roadmap](PLATFORM-ROADMAP.md) for nine levels, practical checks, the first 30 days, 12 delivery packages and release targets.

- [x] Map current lessons and planned releases to M00–M35 without changing existing paths.
- [x] Complete P01 foundation checks and record the [Docker baseline and limitations](00-start-here/P01-audit.md).
- [x] Validate the [P02 local lab runner](00-start-here/06-local-runner.md) with isolated sessions, port conflicts, timeouts and scoped cleanup.
- [x] P03 — Deliver the [local dashboard](00-start-here/07-dashboard.md) with section and slide resume, SQLite progress and verified lab controls.
- [x] P04 — Deliver 12 quizzes, four interactive simulations and the [offline Docker workshop](modules/04-docker-and-containers/workshop.md).
- [x] P05 — Publish [M00–M15](PLATFORM-ROADMAP.md) and verify the [local release](modules/M15-compose/README.md) across a full stack restart.
- [x] P06 — Test the [delivery pipeline](modules/M16-integration/README.md), roll back with PostgreSQL data intact and verify [repeatable configuration](modules/M19-ansible/README.md).
- [x] P07 — Verify local [access policy](modules/M20-cloud/README.md), pod replacement, persistent storage and [GitOps recovery](modules/M23-gitops/README.md) in disposable labs.
- [x] P08 — Correlate a [slow-task alert](modules/M24-metrics/README.md) with logs and traces, measure recovery and make a [release decision](modules/M27-reliability/README.md).
- [x] P09 — Verify [image inventory](modules/M28-supply-chain/README.md), role restrictions and certificate rotation, database replication and [application recovery](modules/M31-disaster-recovery/README.md).
- [x] P10 — Measure capacity in M32, interrupt a worker in M33 and replay the [120 incident simulations](incidents/README.md).
- [x] P11 — Deliver M34–M35, [36 independent exams](exams/README.md), [five capstones](capstones/README.md) and the [final recovery runbook](capstones/M35/README.md).
- [ ] P12 — Verify disconnected installation and reconcile final platform counts.

The phases below track repository releases. Use the expanded roadmap for implementation order within future work. Phase 4 automation can proceed independently.

## Phase 0 — Git & GitHub Bootstrap

- [x] Confirm target remote (`https://github.com/Rohitkr2510/learn_devOps.git`) is reachable and empty
- [x] Initialize local Git repo on branch `main` with `origin`
- [x] Set local `git config user.name` and `user.email`
- [x] Push initial commit to GitHub (`35557e1`)
- [ ] Enable GitHub Secret Scanning, Push Protection, Dependabot alerts, and Branch Protection on `main`
- [x] Install free CodeRabbit GitHub App on `learn_devOps` *(pending live PR verification)*

## Phase 1 — Repo Foundation & Zero-Install Onboarding

- [x] Root governance & GSD docs (`README.md`, `PROJECT.md`, `ROADMAP.md`, `STATE.md`, `GLOSSARY.md`, `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `LICENSE`, `THIRD_PARTY_NOTICES.md`)
- [x] Tool configs (`.gitignore`, `.editorconfig`, `.gitattributes`, `.markdownlint.json`, `.gitleaks.toml`, `.coderabbit.yaml`)
- [x] GitHub templates & Copilot pointer (`.github/copilot-instructions.md`, Issue templates, PR template)
- [x] Zero-install browser lab (`.devcontainer/devcontainer.json`)
- [x] Onboarding guides (`00-start-here/`)
- [x] Deterministic CI workflow (`.github/workflows/ci-validate.yml`) + Dependabot (`.github/dependabot.yml`)

## Phase 2 — Curated Skills Library & Tooling

- [x] Custom repo skills (`devops-lesson-author`, `devops-tutor`, `beginner-readability-audit`, `lab-verifier`, `repo-freshness-reviewer`)
- [x] Skills hub (`skills/README.md`, `skills/skills-manifest.yaml`, `skills/AWESOME-INDEX.md`)
- [x] Pure-stdlib Python helpers (`scripts/validate_skills.py`, `scripts/new_module.py`)
- [x] Wire `validate_skills.py` into `ci-validate.yml`

## Phase 3 — Sample FastAPI App + Beginner Track (`v0.1.0-beginner`)

- [x] Build tiny Python/FastAPI Task & Notes app in `app/` with pytest tests *(documented & wired into CI)*
- [x] Module 01: Linux & Shell *(verified locally 2026-12-26; PR #3 pending)*
- [x] Module 02: Git & GitHub *(verified locally 2026-12-26; PR #4 pending)*
- [x] Module 03: Networking & HTTP *(verified locally 2026-12-26; PR #5 pending)*
- [x] Module 04: Docker & Containers (Dockerfile + Compose) *(verified locally in WSL2 2026-12-26; PR #6 pending)*
- [ ] Test every module from scratch in a clean Codespace
- [ ] Tag `v0.1.0-beginner`

## Phase 4 — Scheduled AI Review & Smoke-Test Loop

- [ ] Add `GEMINI_API_KEY` secret in GitHub repo settings
- [ ] Add `.github/workflows/ai-content-reviewer.yml` (`google-github-actions/run-gemini-cli`, weekly cron + manual trigger, 1-2 modules per run, PR/Issue only)
- [ ] Add `.github/workflows/lab-smoke-test.yml` to run safe `verify.sh` checks on Ubuntu runners
- [ ] Run one manual dry-run and confirm CodeRabbit reviews the agent's PR cleanly

## Phase 5 — Intermediate Track (`v0.2.0-intermediate`)

- [ ] Module 05: CI/CD with GitHub Actions & GHCR
- [ ] Module 06: Infrastructure as Code with Terraform + LocalStack
- [ ] Module 07: Cloud Fundamentals (\$0 emulated IAM, VPC, storage, secrets)
- [ ] Module 08: Kubernetes Basics with Kind / k3d
- [ ] Tag `v0.2.0-intermediate`

## Phase 6 — Advanced & Capstone Track (`v1.0.0`)

- [ ] Module 09: Helm & GitOps (Argo CD on Kind)
- [ ] Module 10: Observability & SRE (Prometheus, Grafana, Loki, OpenTelemetry)
- [ ] Module 11: DevSecOps & Supply-Chain Security (Gitleaks, Trivy, Syft/Cosign)
- [ ] Module 12: Capstone Platform & Outage Drill
- [ ] Three portfolio checkpoints in `projects/`
- [ ] Tag `v1.0.0`

## Phase 7 — Public Launch & Community

- [ ] Optional: GitHub Pages docs site (MkDocs Material)
- [ ] Seed 5 `good first issue` tickets
- [ ] Add live CI / CodeRabbit badges to `README.md`
