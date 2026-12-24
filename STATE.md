# STATE.md

> Live snapshot of where the repository stands right now. Update this at the end of every work session so any human or AI assistant can pick up with zero lost context.

## Current Phase

**Phase 1 & Phase 2 Complete Locally -> Ready for GitHub Push + Phase 3 (`app/` + Module 01)**

## What Exists Now

- Initial commit `35557e1` pushed to `main` on `https://github.com/Rohitkr2510/learn_devOps`
- Free CodeRabbit GitHub App installed (manual **Trigger review** checkbox until the repo reaches 10 stars); **ChatGPT Codex Connector** is also active on PRs
- Secret Push Protection, Dependency graph, Dependabot alerts, and Copilot Autofix enabled
- Complete root governance, onboarding (`00-start-here/`), GSD tracking (`PROJECT.md`, `ROADMAP.md`, `STATE.md`), and `GLOSSARY.md`
- `.devcontainer/devcontainer.json` for zero-install GitHub Codespaces labs
- `.coderabbit.yaml` configured for free open-source beginner-friendly PR reviews
- `.github/workflows/ci-validate.yml` + `.github/dependabot.yml` + Issue/PR templates
- Five custom repo skills under `skills/*/SKILL.md` + `skills-manifest.yaml` + `AWESOME-INDEX.md`
- Pure-stdlib scripts: `scripts/validate_skills.py` and `scripts/new_module.py`

## Immediate Next Actions

1. **Merge PR `fix/ci-markdownlint-and-state`** once `CI Validate` is green and verify CodeRabbit posts its PR review.
2. **You (2 min on GitHub):** Turn on Private Vulnerability Reporting, Malware Alerts, Dependabot security updates, CodeQL Default setup, and the `protect-main` branch ruleset. Check the Dependabot `devcontainers` update log (`network/updates/1821725041`) so we can fix that config too.
3. **Together (`devops-tutor` mode):** Start **Phase 3** by building the tiny Python/FastAPI app in `app/` step by step!

## Deferred Until Phase 4

- `.github/workflows/ai-content-reviewer.yml` (`google-github-actions/run-gemini-cli` with `GEMINI_API_KEY`)
- `.github/workflows/lab-smoke-test.yml` (once `app/` and Module 01 exist)

## Blockers

- GitHub CLI (`gh`) is not installed locally (PR creation and GitHub-side settings use the web UI until `gh` is installed).
- Dependabot `devcontainers` failed on `ghcr.io/devcontainers/features/docker-in-docker:2` (`unknown_error`); upgraded to `:4` (`4.1.4` latest) on `fix/ci-markdownlint-and-state` — re-verify Dependabot after merging to `main`.
