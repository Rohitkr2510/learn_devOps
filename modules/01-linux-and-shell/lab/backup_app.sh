#!/usr/bin/env bash
# Safe backup script for the sample FastAPI app (excludes .venv and __pycache__).
# Usage: bash lab/backup_app.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MODULE_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
REPO_ROOT="$(cd "${MODULE_DIR}/../.." && pwd)"
BACKUP_DIR="${MODULE_DIR}/backups"

if [[ -L "${BACKUP_DIR}" ]]; then
  echo "[FAIL] Move the backups symlink before running this lab." >&2
  exit 1
fi
mkdir -p "${BACKUP_DIR}"

TIMESTAMP="$(date +%Y%m%d-%H%M%S)"
ARCHIVE="${BACKUP_DIR}/app-backup-${TIMESTAMP}-$$.tar.gz"

# Explicitly archive only source + runtime deps (keeps .venv and caches out)
tar -czf "${ARCHIVE}" -C "${REPO_ROOT}" app/main.py app/requirements.txt

echo "Backup created: ${ARCHIVE}"
echo "Contents:"
tar -tzf "${ARCHIVE}"
