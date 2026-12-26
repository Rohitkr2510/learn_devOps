#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKUP_DIR="${SCRIPT_DIR}/backups"

echo "Cleaning up Module 01: Linux & Shell"

if [[ -d "${BACKUP_DIR}" ]]; then
  rm -rf -- "${BACKUP_DIR}"
  echo "Removed ${BACKUP_DIR}"
else
  echo "Nothing to clean up (no backups/ directory found)."
fi
