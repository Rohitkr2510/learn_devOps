#!/usr/bin/env bash
# Log analyzer for our FastAPI/Uvicorn HTTP logs.
# Usage: bash lab/analyze_logs.sh [path/to/logfile]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_FILE="${1:-${SCRIPT_DIR}/sample_app.log}"

if [[ ! -f "${LOG_FILE}" ]]; then
  echo "ERROR: Log file not found: ${LOG_FILE}" >&2
  echo "Hint: Pass a real file path, e.g. bash lab/analyze_logs.sh lab/sample_app.log" >&2
  exit 1
fi

# Count total HTTP request lines (each line containing HTTP/1.1)
TOTAL="$(grep -c 'HTTP/1\.1' "${LOG_FILE}" || true)"

# Count status code groups using field $7 (e.g. 200, 201, 204, 404, 500)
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
# Use `awk 'NR <= 3'` (instead of `head -n 3`) so remaining lines are drained cleanly
# and `sort` never receives SIGPIPE under `set -o pipefail` on large logs.
awk '/HTTP\/1\.1/ { print $5 }' "${LOG_FILE}" \
  | sort \
  | uniq -c \
  | sort -nr \
  | awk 'NR <= 3'
