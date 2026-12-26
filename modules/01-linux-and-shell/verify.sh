#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_FILE="${SCRIPT_DIR}/lab/sample_app.log"
ANALYZE="${SCRIPT_DIR}/lab/analyze_logs.sh"
BACKUP="${SCRIPT_DIR}/lab/backup_app.sh"

echo "Verifying Module 01: Linux & Shell"
FAIL=0

pass() {
  echo "[PASS] $1"
}

fail() {
  echo "[FAIL] $1"
  echo "       Hint: $2"
  FAIL=1
}

if [[ -f "${LOG_FILE}" ]]; then
  pass "lab/sample_app.log exists"
else
  fail "lab/sample_app.log missing" "Restore sample_app.log from Git."
fi

if bash -n "${ANALYZE}" 2>/dev/null; then
  pass "lab/analyze_logs.sh syntax is valid"
else
  fail "lab/analyze_logs.sh has syntax errors" "Run: bash -n lab/analyze_logs.sh"
fi

if bash -n "${BACKUP}" 2>/dev/null; then
  pass "lab/backup_app.sh syntax is valid"
else
  fail "lab/backup_app.sh has syntax errors" "Run: bash -n lab/backup_app.sh"
fi

# Verify analyze_logs.sh produces exact counts
OUTPUT="$(bash "${ANALYZE}" "${LOG_FILE}" 2>&1 || true)"
for expected in "Total requests: 18" "2xx (Success):  13" "4xx (Client):   3" "5xx (Server):   2"; do
  if grep -qF "${expected}" <<< "${OUTPUT}"; then
    pass "analyze_logs.sh reports '${expected}'"
  else
    fail "analyze_logs.sh did not report '${expected}'" "Check awk/grep logic in lab/analyze_logs.sh"
  fi
done

# Verify missing-file error handling exits non-zero
if bash "${ANALYZE}" "${SCRIPT_DIR}/does-not-exist.log" >/dev/null 2>&1; then
  fail "analyze_logs.sh should fail on missing log file" "Add an existence check: if [[ ! -f \"\${LOG_FILE}\" ]]"
else
  pass "analyze_logs.sh safely rejects missing log files"
fi

# Verify backup_app.sh creates a valid archive without .venv
if ! output="$(bash "${BACKUP}")"; then
  fail "Backup failed" "Check that backups is a writable directory."
  exit 1
fi
LATEST_ARCHIVE="$(sed -n 's/^Backup created: //p' <<< "$output")"
if [[ -n "${LATEST_ARCHIVE}" && -s "${LATEST_ARCHIVE}" ]]; then
  pass "backup_app.sh created non-empty archive ($(basename "${LATEST_ARCHIVE}"))"
  ARCHIVE_LIST="$(tar -tzf "${LATEST_ARCHIVE}")"
  if grep -qF "app/main.py" <<< "${ARCHIVE_LIST}" \
    && grep -qF "app/requirements.txt" <<< "${ARCHIVE_LIST}"; then
    pass "backup archive contains app/main.py and app/requirements.txt"
  else
    fail "backup archive is missing expected files" "Check the file paths passed to tar."
  fi
  if grep -qF ".venv" <<< "${ARCHIVE_LIST}"; then
    fail "backup archive should NOT include .venv" "Archive only app/main.py and app/requirements.txt."
  else
    pass "backup archive excludes .venv"
  fi
else
  fail "backup_app.sh did not create a non-empty .tar.gz archive" "Check mkdir -p and tar -czf in lab/backup_app.sh"
fi

if [[ "${FAIL}" -ne 0 ]]; then
  echo ""
  echo "One or more checks failed. See troubleshooting.md for hints."
  exit 1
fi

echo ""
echo "All Module 01 checks passed! Run 'bash cleanup.sh' when finished."
