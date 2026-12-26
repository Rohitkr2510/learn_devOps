#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SANDBOX="${SCRIPT_DIR}/sandbox"

echo "Cleaning up Module 02: Git & GitHub"

if [[ -d "${SANDBOX}" ]]; then
  rm -rf -- "${SANDBOX}"
  echo "Removed ${SANDBOX}"
else
  echo "Nothing to clean up (no sandbox/ directory found)."
fi
