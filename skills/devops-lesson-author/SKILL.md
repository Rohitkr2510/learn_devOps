---
name: devops-lesson-author
description: Author or update a hands-on DevOps module lesson in learn_devOps for complete beginners with zero prior knowledge. Use when creating or rewriting files under modules/.
---

# DevOps Lesson Author

Write every module under `modules/<NN>-<slug>/` so a person who opened a terminal for the first time yesterday can succeed on the first try.

## Required Module Structure

```text
modules/<NN>-<slug>/
├── README.md           # Plain-English lesson + diagram + step-by-step build
├── slides.html         # Offline animated HTML slide deck (concepts, commands, output)
├── lab/                # Starter workspace
├── solution/           # Working reference (spoiler warning)
├── troubleshooting.md  # Break-it-and-fix-it drills + common errors
├── verify.sh           # Automated pass/fail checker
└── cleanup.sh          # Safe cleanup returning machine to clean state
```

## Required `README.md` Sections

1. **Why This Matters (2–3 sentences + everyday analogy)** — explain the real pain point before naming the tool.
2. **What You Will Build** — 1 concrete artifact using the evolving Python/FastAPI app.
3. **Prerequisites & Cost** — list exact tools needed and confirm `$0 local` (Docker, Kind, or LocalStack).
4. **Big-Picture Diagram** — simple ASCII or Mermaid diagram with plain labels.
5. **Step-by-Step Build** — small numbered steps. After every key command, include:
   - What the command does (one short line)
   - Expected output block
   - Windows WSL2 vs macOS/Linux note if behavior differs
6. **Break It & Fix It** — link to `troubleshooting.md` with at least one safe intentional failure.
7. **Verify & Clean Up** — exact commands to run `bash verify.sh` and `bash cleanup.sh`.
8. **New Words Added** — ensure every acronym introduced is explained inline and added to `GLOSSARY.md`.

## Rules

- Never skip "obvious" setup steps (such as `cd` into the exact folder).
- Never use real secrets or paid cloud accounts in default steps.
- Never claim a command works without testing it or flagging it for verification.
