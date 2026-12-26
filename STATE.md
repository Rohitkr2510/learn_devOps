# STATE.md

> Live snapshot of where the repository stands right now. Update this at the end of every work session so any human or AI assistant can pick up with zero lost context.

## Current Phase

**Phase 3 In Progress (branch `feat/module-01-linux-shell`) — Module 01 & concurrency fix verified, ready for PR #3**

## What Exists Now

- Initial commit `35557e1` pushed to `main` on `https://github.com/Rohitkr2510/learn_devOps`
- PR #1 (`2edff1a`) merged: fixed all 32 `markdownlint` errors, bumped `docker-in-docker` to `:4`, and fixed `.coderabbit.yaml` (`profile: "chill"` + schema header)
- PR #2 merged: FastAPI Task API (`app/`), `pytest` suite, full beginner docs, and `test-sample-app` CI job (6/6 checks passed!)
- Concurrency race-condition fix in `app/main.py` (`threading.Lock()`) + regression test verified locally: `6 passed, 1 warning in 0.51s`
- Module 01 (`modules/01-linux-and-shell/`) verified locally: `analyze_logs.sh`, `backup_app.sh`, `verify.sh` passed, and `cleanup.sh` verified idempotent across 2 consecutive runs (2026-12-26)

## Immediate Next Actions

1. **You (2 min):** Commit and push `feat/module-01-linux-shell`, open PR #3 (watch **ShellCheck** run for the first time in CI + all 6 checks!), and merge to `main`.
2. **Next:** Start **Module 02: Git & GitHub** (`modules/02-git-and-github/`).

## Deferred Until Phase 4

- `.github/workflows/ai-content-reviewer.yml` (`google-github-actions/run-gemini-cli` with `GEMINI_API_KEY`)
- `.github/workflows/lab-smoke-test.yml` (once `app/` and Module 01 exist)

## Blockers

- GitHub CLI (`gh`) is not installed locally (PR creation and GitHub-side settings use the web UI until `gh` is installed).
- Dependabot `devcontainers` failed on `ghcr.io/devcontainers/features/docker-in-docker:2` (`unknown_error`); upgraded to `:4` (`4.1.4` latest) on `fix/ci-markdownlint-and-state` — re-verify Dependabot after merging to `main`.
