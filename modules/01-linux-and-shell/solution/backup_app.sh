#!/usr/bin/env bash
# Reference solution — safe backup script for app/main.py and app/requirements.txt.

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

tar -czf "${ARCHIVE}" -C "${REPO_ROOT}" app/main.py app/requirements.txt

echo "Backup created: ${ARCHIVE}"
echo "Contents:"
tar -tzf "${ARCHIVE}"
