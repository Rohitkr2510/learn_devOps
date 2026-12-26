#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SANDBOX="${SCRIPT_DIR}/sandbox"

echo "Cleaning up Module 02: Git & GitHub"

if [[ -L "${SANDBOX}" || -L "${SANDBOX}/.git" ]] ||
   [[ -e "${SANDBOX}" && ! -f "${SANDBOX}/.git/learn-devops-mod02" ]]; then
  echo "[FAIL] Unrecognized sandbox. Move it to a safe location before retrying." >&2
  exit 1
fi
if [[ -d "${SANDBOX}" ]]; then
  rm -rf -- "${SANDBOX}"
  echo "Removed ${SANDBOX}"
else
  echo "Nothing to clean up (no sandbox/ directory found)."
fi
