#!/usr/bin/env bash
# Reference solution — isolated Git sandbox covering branches, conflicts, merge, and revert.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MODULE_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
SANDBOX="${MODULE_DIR}/sandbox"

bash "${MODULE_DIR}/cleanup.sh"
mkdir -p "${SANDBOX}"

git -C "${SANDBOX}" init -b main >/dev/null
touch "${SANDBOX}/.git/learn-devops-mod02"
git -C "${SANDBOX}" config user.name "DevOps Learner"
git -C "${SANDBOX}" config user.email "learner@example.com"
git -C "${SANDBOX}" config core.autocrlf false

printf '%s\n' "Welcome to learn_devOps!" > "${SANDBOX}/notes.txt"
git -C "${SANDBOX}" add notes.txt
git -C "${SANDBOX}" commit -m "feat: add initial notes.txt" >/dev/null

git -C "${SANDBOX}" checkout -q -b feat/add-git
printf '%s\n' "Welcome to learn_devOps — learning Git branches!" > "${SANDBOX}/notes.txt"
git -C "${SANDBOX}" add notes.txt
git -C "${SANDBOX}" commit -m "feat: mention Git branches in greeting" >/dev/null

git -C "${SANDBOX}" checkout -q main
printf '%s\n' "Welcome to learn_devOps — ship safely via PRs!" > "${SANDBOX}/notes.txt"
git -C "${SANDBOX}" add notes.txt
git -C "${SANDBOX}" commit -m "docs: mention PR workflow in greeting" >/dev/null

echo "=== Expected Merge Conflict Markers ==="
if ! git -C "${SANDBOX}" merge --no-edit feat/add-git >/dev/null 2>&1; then
  cat "${SANDBOX}/notes.txt"
else
  echo "ERROR: Expected a merge conflict but merge succeeded unexpectedly." >&2
  exit 1
fi

printf '%s\n' "Welcome to learn_devOps — learning Git branches and shipping via PRs!" > "${SANDBOX}/notes.txt"
git -C "${SANDBOX}" add notes.txt
git -C "${SANDBOX}" commit --no-edit >/dev/null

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
