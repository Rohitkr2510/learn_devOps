# STATE.md

> Live snapshot of where the repository stands right now. Update this at the end of every work session so any human or AI assistant can pick up with zero lost context.

## Current Phase

**Phase 3 In Progress (branch `feat/phase-3-sample-app`) — `app/` + CI tests complete, ready for PR #2**

## What Exists Now

- Initial commit `35557e1` pushed to `main` on `https://github.com/Rohitkr2510/learn_devOps`
- PR #1 (`2edff1a`) merged: fixed all 32 `markdownlint` errors, bumped `docker-in-docker` to `:4`, and fixed `.coderabbit.yaml` (`profile: "chill"` + schema header)
- Free CodeRabbit GitHub App installed (manual **Trigger review** checkbox until the repo reaches 10 stars); **ChatGPT Codex Connector** is also active on PRs
- Secret Push Protection, Dependency graph, Dependabot alerts, and Copilot Autofix enabled
- `app/main.py` (`GET /health`, `GET /tasks`, `POST /tasks`, `DELETE /tasks/{task_id}`) verified live with `curl` (2026-12-26)
- `app/tests/test_main.py` verified locally: `5 passed, 1 warning in 0.44s` via `python -m pytest -v app/tests`
- `app/README.md` fully documented (Git Bash / PowerShell / WSL2 notes, status codes, harmless log explanations, `pytest` import-path gotcha, and verified outputs)
- `.github/workflows/ci-validate.yml` now runs `test-sample-app` (`python -m pytest -v app/tests`) on every PR

## Immediate Next Actions

1. **You (2 min):** Commit and push `feat/phase-3-sample-app`, open PR #2, verify all 6 CI checks pass green, and merge to `main`.
2. **Next:** Scaffold and build **Module 01: Linux & Shell** (`modules/01-linux-and-shell/`)!

## Deferred Until Phase 4

- `.github/workflows/ai-content-reviewer.yml` (`google-github-actions/run-gemini-cli` with `GEMINI_API_KEY`)
- `.github/workflows/lab-smoke-test.yml` (once `app/` and Module 01 exist)

## Blockers

- GitHub CLI (`gh`) is not installed locally (PR creation and GitHub-side settings use the web UI until `gh` is installed).
- Dependabot `devcontainers` failed on `ghcr.io/devcontainers/features/docker-in-docker:2` (`unknown_error`); upgraded to `:4` (`4.1.4` latest) on `fix/ci-markdownlint-and-state` — re-verify Dependabot after merging to `main`.
