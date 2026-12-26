#!/usr/bin/env bash
# Hands-on Git sandbox practice: branches, merge conflict rescue, and git revert.
# Runs entirely inside modules/02-git-and-github/sandbox (never touches learn_devOps history!).

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MODULE_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
SANDBOX="${MODULE_DIR}/sandbox"

# Start from a clean practice directory so this script is safe to re-run
bash "${MODULE_DIR}/cleanup.sh"
mkdir -p "${SANDBOX}"

# 1. Initialize a brand-new sandbox repo on branch `main`
git -C "${SANDBOX}" init -b main >/dev/null
touch "${SANDBOX}/.git/learn-devops-mod02"
git -C "${SANDBOX}" config user.name "DevOps Learner"
git -C "${SANDBOX}" config user.email "learner@example.com"
git -C "${SANDBOX}" config core.autocrlf false

printf '%s\n' "Welcome to learn_devOps!" > "${SANDBOX}/notes.txt"
git -C "${SANDBOX}" add notes.txt
git -C "${SANDBOX}" commit -m "feat: add initial notes.txt" >/dev/null

# 2. Create branch `feat/add-git` and edit line 1
git -C "${SANDBOX}" checkout -q -b feat/add-git
printf '%s\n' "Welcome to learn_devOps — learning Git branches!" > "${SANDBOX}/notes.txt"
git -C "${SANDBOX}" add notes.txt
git -C "${SANDBOX}" commit -m "feat: mention Git branches in greeting" >/dev/null

# 3. Return to `main` and edit the SAME line differently (sets up a real merge conflict!)
git -C "${SANDBOX}" checkout -q main
printf '%s\n' "Welcome to learn_devOps — ship safely via PRs!" > "${SANDBOX}/notes.txt"
git -C "${SANDBOX}" add notes.txt
git -C "${SANDBOX}" commit -m "docs: mention PR workflow in greeting" >/dev/null

# 4. Attempt merge — conflict is EXPECTED here (so guard with `if !`)
echo "=== Expected Merge Conflict Markers ==="
if ! git -C "${SANDBOX}" merge --no-edit feat/add-git >/dev/null 2>&1; then
  cat "${SANDBOX}/notes.txt"
else
  echo "ERROR: Expected a merge conflict but merge succeeded unexpectedly." >&2
  exit 1
fi

# 5. Resolve the conflict by keeping BOTH ideas cleanly, then finish the merge commit
printf '%s\n' "Welcome to learn_devOps — learning Git branches and shipping via PRs!" > "${SANDBOX}/notes.txt"
git -C "${SANDBOX}" add notes.txt
git -C "${SANDBOX}" commit --no-edit >/dev/null

# 6. Practice a safe undo (`git revert`) instead of rewriting history
printf '%s\n' "Accidental typo line" >> "${SANDBOX}/notes.txt"
git -C "${SANDBOX}" add notes.txt
git -C "${SANDBOX}" commit -m "fix: temporary bad change to practice revert" >/dev/null
git -C "${SANDBOX}" revert --no-edit HEAD >/dev/null

echo ""
echo "=== Final Resolved notes.txt ==="
cat "${SANDBOX}/notes.txt"

echo ""
echo "=== Commit Graph (notice merge + revert!) ==="
git -C "${SANDBOX}" log --oneline --graph --all
