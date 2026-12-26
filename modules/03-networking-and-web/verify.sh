#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
PROXY_SCRIPT="${SCRIPT_DIR}/lab/mini_proxy.py"
INSPECT_SCRIPT="${SCRIPT_DIR}/lab/inspect_http.sh"
NGINX_CONF="${SCRIPT_DIR}/lab/nginx.conf"
RUN_DIR="$(mktemp -d)"

APP_PORT="${APP_PORT:-18000}"
PROXY_PORT="${PROXY_PORT:-18080}"
APP_URL="http://127.0.0.1:${APP_PORT}"
PROXY_URL="http://127.0.0.1:${PROXY_PORT}"

echo "Verifying Module 03: Networking & HTTP"
FAIL=0
APP_PID=""
PROXY_PID=""

pass() {
  echo "[PASS] $1"
}

fail() {
  echo "[FAIL] $1"
  echo "       Hint: $2"
  FAIL=1
}

cleanup_procs() {
  if [[ -n "${PROXY_PID}" ]]; then
    kill "${PROXY_PID}" >/dev/null 2>&1 || true
    wait "${PROXY_PID}" >/dev/null 2>&1 || true
  fi
  if [[ -n "${APP_PID}" ]]; then
    kill "${APP_PID}" >/dev/null 2>&1 || true
    wait "${APP_PID}" >/dev/null 2>&1 || true
  fi
  rm -rf -- "${RUN_DIR}"
  if [[ "${1:-}" == "--serve" ]]; then rm -f .ready; fi
}
trap 'cleanup_procs "${1:-}"' EXIT

# Prefer project venv Python so uvicorn is available on Windows Git Bash, Linux, and macOS
if [[ "${OSTYPE}" == msys* && -x "${REPO_ROOT}/app/.venv/Scripts/python.exe" ]]; then
  PYTHON_BIN="${REPO_ROOT}/app/.venv/Scripts/python.exe"
elif [[ -x "${REPO_ROOT}/app/.venv/bin/python" ]]; then
  PYTHON_BIN="${REPO_ROOT}/app/.venv/bin/python"
elif command -v python3 >/dev/null 2>&1; then
  PYTHON_BIN="python3"
else
  PYTHON_BIN="python"
fi

if bash -n "${INSPECT_SCRIPT}" 2>/dev/null; then
  pass "lab/inspect_http.sh syntax is valid"
else
  fail "lab/inspect_http.sh has syntax errors" "Run: bash -n lab/inspect_http.sh"
fi

if "${PYTHON_BIN}" -m py_compile "${PROXY_SCRIPT}" 2>/dev/null; then
  pass "lab/mini_proxy.py syntax is valid"
else
  fail "lab/mini_proxy.py has syntax errors" "Check Python syntax in lab/mini_proxy.py"
fi

if [[ -f "${NGINX_CONF}" ]] \
  && grep -qF "proxy_pass" "${NGINX_CONF}" \
  && grep -qF "return 403" "${NGINX_CONF}"; then
  pass "lab/nginx.conf includes proxy_pass and 403 block rule"
else
  fail "lab/nginx.conf is missing proxy_pass or return 403" "Restore lab/nginx.conf"
fi

if ! "${PYTHON_BIN}" - "${APP_PORT}" "${PROXY_PORT}" <<'PY'
import socket
import sys
with socket.socket() as app, socket.socket() as proxy:
    try:
        for sock, port in zip((app, proxy), sys.argv[1:]):
            if not port.isdecimal() or not 1 <= int(port) <= 65535:
                raise ValueError("Choose a port from 1 to 65535")
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            sock.bind(("127.0.0.1", int(port)))
            sock.listen()
    except (OSError, ValueError) as exc:
        sys.exit(f"Port {port} unavailable. {exc}")
PY
then
  fail "Cannot bind lab ports" "Set APP_PORT and PROXY_PORT to two free ports."
  exit 1
fi
(
  cd "${REPO_ROOT}"
  exec "${PYTHON_BIN}" -m uvicorn app.main:app --host 127.0.0.1 --port "${APP_PORT}"
) > "${RUN_DIR}/app.log" 2>&1 &
APP_PID=$!

"${PYTHON_BIN}" "${PROXY_SCRIPT}" --listen-port "${PROXY_PORT}" --target "${APP_URL}" \
  > "${RUN_DIR}/proxy.log" 2>&1 &
PROXY_PID=$!

wait_for() {
  local url="$1"
  local _
  for _ in $(seq 1 25); do
    if curl --noproxy "*" --max-time 2 -sf "${url}" >/dev/null 2>&1; then
      return 0
    fi
    sleep 0.2
  done
  return 1
}

if wait_for "${APP_URL}/health"; then
  pass "FastAPI backend reachable on ${APP_URL}/health"
else
  fail "FastAPI backend did not start on ${APP_URL}" "Ensure app/.venv is installed (pip install -r app/requirements-dev.txt)."
fi

if wait_for "${PROXY_URL}/health"; then
  pass "Reverse proxy reachable on ${PROXY_URL}/health"
else
  fail "Reverse proxy did not start on ${PROXY_URL}" "Check port ${PROXY_PORT} is free."
fi

if (( FAIL )) || ! kill -0 "${APP_PID}" 2>/dev/null || ! kill -0 "${PROXY_PID}" 2>/dev/null; then
  fail "Lab startup failed" "Check both ports and the local Python environment."
  exit 1
fi

# The local runner requests a live proxy. Leave the destructive 502 drill
# to a separate verification run on another pair of ports.
if [[ "${1:-}" == "--serve" ]]; then
  touch .ready
  while [[ ! -e .stop ]] && (( SECONDS < 3600 )); do
    kill -0 "${APP_PID}" && kill -0 "${PROXY_PID}" || exit 1
    sleep 0.25
  done
  exit 0
fi

HEALTH_RESP="$(curl --noproxy "*" --max-time 5 -sS -i "${PROXY_URL}/health" 2>&1 || true)"
if grep -qF "200 OK" <<< "${HEALTH_RESP}" \
  && grep -qiF "X-Forwarded-By: learn-devops-proxy" <<< "${HEALTH_RESP}" \
  && grep -qF '"status":"ok"' <<< "${HEALTH_RESP}"; then
  pass "proxy forwards /health (200) and stamps X-Forwarded-By header"
else
  fail "proxy /health response missing expected status or header" "Inspect lab/mini_proxy.py"
fi

"${PYTHON_BIN}" "${SCRIPT_DIR}/../../scripts/verify_tasks.py" "${PROXY_PORT}" || FAIL=1

SECRET_RESP="$(curl --noproxy "*" --max-time 5 -sS -i "${PROXY_URL}/secret?bypass=1" 2>&1 || true)"
if grep -qF "403 Forbidden" <<< "${SECRET_RESP}"; then
  pass "proxy blocks /secret?bypass=1 with 403 Forbidden"
else
  fail "proxy did not block /secret" "Check normalized_path block rule in lab/mini_proxy.py"
fi

MISSING_RESP="$(curl --noproxy "*" --max-time 5 -sS -i "${PROXY_URL}/nope" 2>&1 || true)"
if grep -qF "404 Not Found" <<< "${MISSING_RESP}"; then
  pass "proxy forwards upstream 404 Not Found cleanly"
else
  fail "proxy did not forward 404 Not Found" "Check HTTPError handling in lab/mini_proxy.py"
fi

# Verify 502 Bad Gateway when backend is stopped
kill "${APP_PID}" >/dev/null 2>&1 || true
wait "${APP_PID}" >/dev/null 2>&1 || true
APP_PID=""

BAD_GW_RESP="$(curl --noproxy "*" --max-time 5 -sS -i "${PROXY_URL}/health" 2>&1 || true)"
if grep -qF "502 Bad Gateway" <<< "${BAD_GW_RESP}"; then
  pass "proxy returns 502 Bad Gateway when FastAPI backend is down"
else
  fail "proxy did not return 502 when backend stopped" "Check URLError handling in lab/mini_proxy.py"
fi

if [[ "${FAIL}" -ne 0 ]]; then
  echo ""
  echo "One or more checks failed. See troubleshooting.md for hints."
  exit 1
fi

echo ""
echo "All Module 03 checks passed! Run 'bash cleanup.sh' when finished."
