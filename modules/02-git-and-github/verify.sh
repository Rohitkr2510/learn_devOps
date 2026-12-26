#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PRACTICE="${SCRIPT_DIR}/lab/git_practice.sh"
SANDBOX="${SCRIPT_DIR}/sandbox"

echo "Verifying Module 02: Git & GitHub"
FAIL=0

pass() {
  echo "[PASS] $1"
}

fail() {
  echo "[FAIL] $1"
  echo "       Hint: $2"
  FAIL=1
}

if bash -n "${PRACTICE}" 2>/dev/null; then
  pass "lab/git_practice.sh syntax is valid"
else
  fail "lab/git_practice.sh has syntax errors" "Run: bash -n lab/git_practice.sh"
fi

if [[ "${1:-}" == "--existing" ]]; then
  [[ -f "${SANDBOX}/.git/learn-devops-mod02" ]] || { fail "Missing practice repository" "Reset the lab."; exit 1; }
elif bash "${PRACTICE}" >/dev/null; then
  pass "lab/git_practice.sh executed cleanly"
else
  fail "lab/git_practice.sh exited non-zero" "Run: bash lab/git_practice.sh to inspect the error."
  exit 1
fi

if [[ -d "${SANDBOX}/.git" ]]; then
  pass "sandbox Git repository created"
else
  fail "sandbox/.git missing" "Check git init inside lab/git_practice.sh"
fi

NOTES="$(cat "${SANDBOX}/notes.txt" 2>/dev/null || true)"
if grep -qF "<<<<<<<" <<< "${NOTES}" \
  || grep -qF "=======" <<< "${NOTES}" \
  || grep -qF ">>>>>>>" <<< "${NOTES}"; then
  fail "conflict markers still exist in sandbox/notes.txt" "Remove <<<<<<<, =======, and >>>>>>> markers when resolving."
else
  pass "conflict markers cleanly removed from sandbox/notes.txt"
fi

if grep -qF "Git branches" <<< "${NOTES}" && grep -qF "shipping via PRs" <<< "${NOTES}"; then
  pass "resolved notes.txt keeps both merged ideas"
else
  fail "resolved notes.txt is missing one of the merged ideas" "Keep both Git branches and shipping via PRs."
fi

if grep -qF "Accidental typo line" <<< "${NOTES}"; then
  fail "reverted typo line should not remain in notes.txt" "Confirm git revert --no-edit HEAD ran cleanly."
else
  pass "reverted typo line removed cleanly"
fi

LOG_ALL="$(git -C "${SANDBOX}" log --oneline)"
LOG_MERGES="$(git -C "${SANDBOX}" log --merges --oneline)"
STATUS_OUT="$(git -C "${SANDBOX}" status --porcelain)"

if [[ -n "${LOG_MERGES}" ]]; then
  pass "history includes a merge commit"
else
  fail "no merge commit found in sandbox history" "Finish resolving the conflict with git commit."
fi

if grep -qF 'Revert "' <<< "${LOG_ALL}"; then
  pass "history includes a safe git revert commit"
else
  fail "no revert commit found in sandbox history" "Run git revert --no-edit HEAD."
fi

if grep -qF "feat:" <<< "${LOG_ALL}" && grep -qF "fix:" <<< "${LOG_ALL}"; then
  pass "Conventional Commits (feat:, fix:) used in history"
else
  fail "missing Conventional Commit prefixes" "Use feat:, fix:, or docs: prefixes."
fi

if [[ -z "${STATUS_OUT}" ]]; then
  pass "sandbox working tree is clean"
else
  fail "sandbox has uncommitted changes" "Check git -C sandbox status."
fi

if [[ "${FAIL}" -ne 0 ]]; then
  echo ""
  echo "One or more checks failed. See troubleshooting.md for hints."
  exit 1
fi

echo ""
echo "All Module 02 checks passed! Run 'bash cleanup.sh' when finished."
