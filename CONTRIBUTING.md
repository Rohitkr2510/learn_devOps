# Contributing to `learn_devOps`

Thank you for helping make DevOps approachable for everyone! Every improvement — even fixing one confusing sentence or typo — is genuinely valuable.

## Golden Rule

Ask yourself: **"Could someone who opened a terminal for the first time yesterday follow this without getting stuck?"**

## Ways to Contribute

1. **Fix a confusing step** in any `modules/*/README.md` or `00-start-here/` guide.
2. **Add a troubleshooting entry** to `troubleshooting.md` when you hit and solve an error.
3. **Improve a `verify.sh` or `cleanup.sh` script** so checks work cleanly on WSL2, macOS, Linux, and Codespaces.
4. **Add or refine a skill** under `skills/` (must pass `python scripts/validate_skills.py`).
5. **Propose a new lab or mini-project** by opening an Issue first.

## Workflow

1. Fork or branch from `main` (for example: `docs/clarify-docker-step-2`).
2. Make a small, focused change.
3. Run checks locally where possible:
   - `python scripts/validate_skills.py`
   - `bash -n path/to/script.sh`
4. Open a Pull Request using the PR template.
5. Automated CI checks and **CodeRabbit** will review your PR — reply to `@coderabbitai` if you want help fixing suggestions.

## Pull Request Checklist

- [ ] No real secrets, tokens, or personal credentials included
- [ ] Every new acronym is explained on first use and added to `GLOSSARY.md`
- [ ] Labs stay \$0 local-first (no paid cloud account required)
- [ ] `cleanup.sh` removes anything created by the lab
- [ ] CI checks pass

## Attribution

If referencing external repos or open-source skills, link them cleanly and update `THIRD_PARTY_NOTICES.md`. Do not paste unvetted third-party scripts directly into this repo.

## Create a beginner module

From the repository root in Bash, choose an unused two-digit folder number and a short lowercase name. This example uses the next legacy slot.

```bash
python3 scripts/new_module.py 05 delivery "Delivery"
```

Expect `[PASS] Scaffolded modules/05-delivery`. The generator refuses duplicate numbers. The folder number and the [learning path key](PLATFORM-ROADMAP.md) are separate.

The generator also creates `module.yaml` in the JSON subset of YAML. A draft stays out of `./devops modules` until you implement its runner behavior in `scripts/lab_runner.py`, add tests, set tools, ports and limits, and remove the draft flag. See [runner checks](00-start-here/06-local-runner.md#maintainer-checks).

Fill in the guide, interactive slides, lab, reference solution and troubleshooting drill. The starter verifier intentionally fails until you replace the placeholder with real checks. Include expected output, a failure hint, an independent challenge and cleanup scoped to your own resources. Run verification twice and cleanup twice. See the [foundation audit](00-start-here/P01-audit.md) for the four-module regression test.
