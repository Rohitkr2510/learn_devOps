# STATE.md

> Live snapshot of where the repository stands right now. Update this at the end of every work session so any human or AI assistant can pick up with zero lost context.

## Current Phase

**Phase 3 In Progress (branch `feat/module-03-networking-http`) — Module 03 + animated slides (01–03) verified, ready for PR #5**

## What Exists Now

- Initial commit `35557e1` pushed to `main` on `https://github.com/Rohitkr2510/learn_devOps`
- PR #1 (`2edff1a`) merged: fixed `markdownlint` errors, bumped `docker-in-docker` to `:4`, and fixed `.coderabbit.yaml`
- PR #2 merged: FastAPI Task API (`app/`), `pytest` suite, docs, and `test-sample-app` CI job
- PR #3 (`a3f7ecd`) merged: Module 01 (`modules/01-linux-and-shell/`), concurrency fix (`6 passed`), ShellCheck `SC2337` + `SIGPIPE` fixes — 6/6 CI checks green!
- PR #4 (`03e25b1`) merged: Module 02 (`modules/02-git-and-github/`) — 6/6 CI checks green + Codex expected-output fix (`b119866`)!
- Interactive offline animated slide decks (`slides.html`) built for Modules 01, 02, and 03 (`node --check` valid, 9 slides each) and mandated across `AGENTS.md`, `README.md`, `skills/devops-lesson-author/SKILL.md`, and `scripts/new_module.py`
- Module 03 (`modules/03-networking-and-web/`) verified locally: `verify.sh` 10/10 `[PASS]` (including `403` bypass block & live `502 Bad Gateway`), `cleanup.sh` idempotent across 2 runs (2026-12-26)

## Immediate Next Actions

1. **You (2 min):** Commit and push `feat/module-03-networking-http`, open PR #5, verify all 6 CI checks pass green (including ShellCheck), and merge to `main`.
2. **Next:** Start **Module 04: Docker & Containers** (`modules/04-docker-and-containers/`) — completing the Beginner Track (`v0.1.0-beginner`)!

## Deferred Until Phase 4

- `.github/workflows/ai-content-reviewer.yml` (`google-github-actions/run-gemini-cli` with `GEMINI_API_KEY`)
- `.github/workflows/lab-smoke-test.yml` (once `app/` and Module 01 exist)

## Blockers

- GitHub CLI (`gh`) is not installed locally (PR creation and GitHub-side settings use the web UI until `gh` is installed).
- Dependabot `devcontainers` failed on `ghcr.io/devcontainers/features/docker-in-docker:2` (`unknown_error`); upgraded to `:4` (`4.1.4` latest) on `fix/ci-markdownlint-and-state` — re-verify Dependabot after merging to `main`.
