# STATE.md

> Live snapshot of where the repository stands right now. Update this at the end of every work session so any human or AI assistant can pick up with zero lost context.

## Current Phase

**Phase 1 & Phase 2 Complete Locally -> Ready for GitHub Push + Phase 3 (`app/` + Module 01)**

## What Exists Now

- Local Git repository initialized on `main` pointing to `https://github.com/Rohitkr2510/learn_devOps.git`
- Complete root governance, onboarding (`00-start-here/`), GSD tracking (`PROJECT.md`, `ROADMAP.md`, `STATE.md`), and `GLOSSARY.md`
- `.devcontainer/devcontainer.json` for zero-install GitHub Codespaces labs
- `.coderabbit.yaml` configured for free open-source beginner-friendly PR reviews
- `.github/workflows/ci-validate.yml` + `.github/dependabot.yml` + Issue/PR templates
- Five custom repo skills under `skills/*/SKILL.md` + `skills-manifest.yaml` + `AWESOME-INDEX.md`
- Pure-stdlib scripts: `scripts/validate_skills.py` and `scripts/new_module.py`

## Immediate Next Actions

1. **You (5 min):** Set `git config user.name` and `git config user.email`, commit, and push `main` to GitHub.
2. **You (5 min on GitHub):** Install the free CodeRabbit GitHub App on `learn_devOps`, enable Secret Scanning + Push Protection, and turn on Branch Protection on `main`.
3. **Together (`devops-tutor` mode):** Start **Phase 3** by building the tiny Python/FastAPI app in `app/` step by step!

## Deferred Until Phase 4

- `.github/workflows/ai-content-reviewer.yml` (`google-github-actions/run-gemini-cli` with `GEMINI_API_KEY`)
- `.github/workflows/lab-smoke-test.yml` (once `app/` and Module 01 exist)

## Blockers

- Local `git config user.name` / `user.email` are not yet set (needed before creating the first commit).
- GitHub CLI (`gh`) is not installed locally (GitHub-side settings can be configured in the web UI, or after installing `gh`).
