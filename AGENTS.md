# AGENTS.md

Universal instructions for **every** AI coding assistant, CLI agent, and automated reviewer working inside `learn_devOps` (Antigravity, Claude Code, Codex CLI, Cursor, Gemini CLI, GitHub Copilot).

## Mission & Audience

This repository teaches DevOps from **absolute zero to production-ready** by building one real **Python/FastAPI** app across 12 hands-on, **\$0 local-first** labs (Docker, Kind, LocalStack, GitHub Actions free tier).

Always assume the reader is **seeing DevOps for the very first time**.

## Non-Negotiable Rules

1. **Plan before editing:** For any multi-file change, state the small plan first (inspired by `obra/superpowers`). Keep changes focused and atomic (inspired by GSD).
2. **Track state persistently:** Update `STATE.md` and `ROADMAP.md` whenever a milestone, module, or phase changes.
3. **Never push directly to `main`:** Automated agents and contributors must always work on a branch and open a Pull Request (or Issue).
4. **Never commit secrets:** No real API keys, tokens, passwords, private keys, or personal `.env` files. Use `.env.example` placeholders only.
5. **Free & local-first:** Never require a paid cloud account or credit card for a core module step. Default to Docker, Kind, LocalStack, or free-tier GitHub features.
6. **Verify before claiming done:** Run relevant checks (`python scripts/validate_skills.py`, `shellcheck`, tests, `verify.sh`) and report exact outputs. Never claim a command works without testing it or clearly marking it untested.
7. **Beginner-first writing:**
   - Explain every acronym on first use and add it to `GLOSSARY.md`.
   - Include expected output after key commands so learners know they succeeded.
   - Include OS notes whenever Windows PowerShell differs from Bash/WSL2/macOS/Linux.
   - Every module must have `README.md`, `slides.html` (offline animated interactive slide deck), `lab/`, `solution/`, `troubleshooting.md`, `verify.sh`, and `cleanup.sh`.
8. **Supply-chain safety for skills:**
   - Never vendor unvetted third-party `SKILL.md` files or scripts.
   - Track external references in `skills/skills-manifest.yaml` with upstream URL, pinned commit/tag, license, and security review status.
   - Keep custom repo skills compliant with the `agentskills.io` `SKILL.md` spec (checked by `scripts/validate_skills.py`).
9. **Pin third-party GitHub Actions to full commit SHAs** with a trailing version comment (e.g. `# v4.2.2`), and give workflows minimal `permissions:`.

## Repository Skills

Check `skills/` before starting specialized work:

- `skills/devops-lesson-author/SKILL.md` — writing or editing module lessons
- `skills/devops-tutor/SKILL.md` — coaching the user hands-on without spoiling answers
- `skills/beginner-readability-audit/SKILL.md` — auditing docs for absolute beginners
- `skills/lab-verifier/SKILL.md` — testing labs and writing `verify.sh` / `cleanup.sh`
- `skills/repo-freshness-reviewer/SKILL.md` — checking outdated tools, tags, actions, and links

## Read Order for New Sessions

1. `PROJECT.md` (mission & locked decisions)
2. `STATE.md` (current status & next action)
3. `ROADMAP.md` (what comes next)
4. Only the specific module or skill file relevant to the task.
