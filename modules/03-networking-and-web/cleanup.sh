#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RUN_DIR="${SCRIPT_DIR}/.run"

echo "Cleaning up Module 03: Networking & HTTP"

if [[ -d "${RUN_DIR}" ]]; then
  rm -rf -- "${RUN_DIR}"
  echo "Removed ${RUN_DIR}"
else
  echo "Nothing to clean up (no .run/ directory found)."
fi
