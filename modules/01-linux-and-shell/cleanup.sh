#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKUP_DIR="${SCRIPT_DIR}/backups"

echo "Cleaning up Module 01: Linux & Shell"

if [[ -L "${BACKUP_DIR}" ]]; then
  echo "[FAIL] Refusing to follow a backups symlink." >&2
  exit 1
fi
shopt -s nullglob
count=0
for archive in "${BACKUP_DIR}"/app-backup-*.tar.gz; do
  if [[ "${archive##*/}" =~ ^app-backup-[0-9]{8}-[0-9]{6}(-[0-9]+)?\.tar\.gz$ ]]; then
    rm -f -- "$archive"
    ((count += 1))
  fi
done
echo "Removed $count lab archive(s)."
rmdir "${BACKUP_DIR}" 2>/dev/null || true
