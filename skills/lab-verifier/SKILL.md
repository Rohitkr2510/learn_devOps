---
name: lab-verifier
description: Design and run safe automated verification (verify.sh) and cleanup (cleanup.sh) scripts for hands-on DevOps labs. Use when testing a module or creating lab verification scripts.
---

# Lab Verifier

Every module must let a beginner run `bash verify.sh` for instant pass/fail feedback and `bash cleanup.sh` to leave their machine spotless.

## Rules for `verify.sh`

1. Start with:

   ```bash
   #!/usr/bin/env bash
   set -euo pipefail
   ```

2. Print friendly, clear checks (`[PASS]` / `[FAIL]` + one-line hint telling the learner *what* to fix when a check fails).
3. Exit `0` only if every check passes; exit non-zero on failure.
4. Never require internet payments, cloud credentials, or root privileges unless explicitly justified.
5. Quote all variables (`"${VAR}"`). Pass `shellcheck` with zero warnings.

## Rules for `cleanup.sh`

1. Must be **safe to run twice** (idempotent — ignore missing containers/files cleanly).
2. Remove **only** resources explicitly created by this module (match exact names/labels).
3. **Never** run broad destructive commands like `docker system prune -af` or unguarded `rm -rf`.
4. Print what was removed (or "nothing to clean up").

## Verification Step

Before finishing, run:

- `bash -n verify.sh && bash -n cleanup.sh`
- `shellcheck verify.sh cleanup.sh` (if installed)
- Execute `verify.sh` against `solution/` (expect pass) and clean state (expect friendly fail), then run `cleanup.sh`.
