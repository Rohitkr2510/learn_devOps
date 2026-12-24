# Security Policy

## Golden Rule for Learners

**Never commit real secrets** (API keys, cloud access keys, passwords, SSH private keys, `.env` files, or tokens) to this repository or your public fork.

If you accidentally push a secret:

1. **Revoke/rotate it immediately** in the provider's dashboard (deleting the commit alone is not enough — Git remembers history).
2. Clean it from history if needed (`git filter-repo`), then notify the maintainer if it touched this repo.

## Reporting a Vulnerability

If you discover a security bug in this repo's workflows, scripts, skills, or labs (for example, a command injection risk, prompt-injection instruction in a skill, or unsafe GitHub Action permission):

- **Do not** open a public Issue with exploit details.
- Report it privately using GitHub's **Security → Report a vulnerability** tab (Private Vulnerability Reporting) on `https://github.com/Rohitkr2510/learn_devOps`.

## Repository Security Practices

- All third-party GitHub Actions are pinned to **full commit SHAs**.
- Automated workflows use **least-privilege `permissions:`** and never commit straight to `main`.
- **Gitleaks** scans every PR for accidentally committed secrets.
- External Agent Skills are **linked and manifested** (`skills/skills-manifest.yaml`), never blindly copied without review.
- `scripts/validate_skills.py` checks every `SKILL.md` for valid frontmatter and suspicious patterns.
