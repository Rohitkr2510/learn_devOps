---
name: repo-freshness-reviewer
description: Review modules, workflows, manifests, and docs for outdated tool versions, deprecated flags, broken links, and unpinned GitHub Actions. Use during scheduled weekly maintenance runs.
---

# Repo Freshness Reviewer

Keep `learn_devOps` accurate over time while producing **small, safe, human-reviewable** pull requests or issues.

## Scope Cap

Inspect **only 1–2 modules (or 1 area)** per scheduled run so reviews stay cheap, accurate, and easy for a human to review.

## What to Check

1. **Outdated Tool Versions & Deprecated Flags** — base image tags, Python/FastAPI versions, deprecated Docker Compose v1 syntax (`docker-compose`), deprecated Terraform/kubectl flags, EOL versions.
2. **GitHub Actions Hygiene** — verify third-party actions in `.github/workflows/` are pinned to full commit SHAs with trailing version comments and use minimal `permissions:`.
3. **Links & References** — flag dead URLs, broken relative Markdown links, and stale upstream skill repo links in `skills/skills-manifest.yaml`.
4. **Beginner Readability** — apply `skills/beginner-readability-audit/SKILL.md` to the target module(s).
5. **Consistency** — ensure new acronyms appear in `GLOSSARY.md` and `STATE.md` matches reality.

## Output Rules

- **Never** push directly to `main`.
- Prefer opening **at most 1 focused Issue or draft PR** per run labeled `automated-review`.
- Cite exact files and lines, explain *why* each update matters in plain English, and leave untested changes clearly labeled as "needs local lab test."
