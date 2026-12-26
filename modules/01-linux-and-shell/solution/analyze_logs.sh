#!/usr/bin/env bash
# Reference solution — identical working version of analyze_logs.sh.
# Usage: bash solution/analyze_logs.sh [path/to/logfile]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEFAULT_LOG="${SCRIPT_DIR}/../lab/sample_app.log"
LOG_FILE="${1:-${DEFAULT_LOG}}"

if [[ ! -f "${LOG_FILE}" ]]; then
  echo "ERROR: Log file not found: ${LOG_FILE}" >&2
  exit 1
fi

TOTAL="$(grep -c 'HTTP/1\.1' "${LOG_FILE}" || true)"
COUNT_2XX="$(awk '/HTTP\/1\.1/ && $7 ~ /^2[0-9][0-9]$/ { c++ } END { print c + 0 }' "${LOG_FILE}")"
COUNT_4XX="$(awk '/HTTP\/1\.1/ && $7 ~ /^4[0-9][0-9]$/ { c++ } END { print c + 0 }' "${LOG_FILE}")"
COUNT_5XX="$(awk '/HTTP\/1\.1/ && $7 ~ /^5[0-9][0-9]$/ { c++ } END { print c + 0 }' "${LOG_FILE}")"

echo "=== Log Summary: $(basename "${LOG_FILE}") ==="
echo "Total requests: ${TOTAL}"
echo "2xx (Success):  ${COUNT_2XX}"
echo "4xx (Client):   ${COUNT_4XX}"
echo "5xx (Server):   ${COUNT_5XX}"
echo ""
echo "Top 3 Endpoints:"
awk '/HTTP\/1\.1/ { print $5 }' "${LOG_FILE}" \
  | sort \
  | uniq -c \
  | sort -nr \
  | awk 'NR <= 3'
