#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMPOSE_FILE="${SCRIPT_DIR}/lab/docker-compose.yml"
PROJECT_NAME="learn-devops-mod04-check-$$-$RANDOM"
PYTHON_BIN=python3
if [[ "${1:-}" == "--existing" ]]; then
  [[ "${2:-}" =~ ^learn-devops-[a-f0-9]{32}$ ]] || exit 1
  PROJECT_NAME="$2"
fi
export LAB_IMAGE="learn-devops-api:${PROJECT_NAME}"
export PROXY_PORT="${PROXY_PORT:-18080}"
PROXY_URL="http://127.0.0.1:${PROXY_PORT}"

echo "Verifying Module 04: Docker & Containers"
FAIL=0

pass() {
  echo "[PASS] $1"
}

fail() {
  echo "[FAIL] $1"
  echo "       Hint: $2"
  FAIL=1
}

compose() {
  docker compose -p "${PROJECT_NAME}" -f "${COMPOSE_FILE}" "$@"
}

cleanup_stack() {
  local rc=$?
  if (( rc != 0 )); then
    echo "Last 50 log lines per service before cleanup" >&2
    compose logs --no-color --tail 50 >&2 || true
  fi
  if ! compose down; then
    fail "Could not remove verification stack ${PROJECT_NAME}" "Check Docker and retry Compose down for this project."
    rc=1
  fi
  if docker image inspect "${LAB_IMAGE}" >/dev/null 2>&1; then
    docker image rm "${LAB_IMAGE}" >/dev/null || rc=1
  fi
  if (( rc == 0 )); then
    echo "All Module 04 checks passed! Verification stack removed."
  fi
  exit "${rc}"
}

if ! command -v python3 >/dev/null || ! command -v curl >/dev/null; then
  fail "Missing python3 or curl" "Follow the local setup guide."
  exit 1
fi
if [[ ! "${PROXY_PORT}" =~ ^[1-9][0-9]{0,4}$ ]] || (( PROXY_PORT > 65535 )); then
  fail "Invalid proxy port" "Choose a port from 1 to 65535."
  exit 1
fi

if command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1; then
  pass "Docker Engine is installed and reachable"
else
  fail "Docker Engine is not reachable" "Run inside WSL2 Ubuntu/Linux/Codespaces where Docker is running (see troubleshooting.md)."
  exit 1
fi

if docker compose version >/dev/null 2>&1; then
  pass "Docker Compose v2+ plugin is available"
else
  fail "docker compose plugin missing" "Use Docker Compose v2+ ('docker compose', not 'docker-compose')."
  exit 1
fi

if compose config --quiet; then
  pass "lab/docker-compose.yml syntax is valid"
else
  fail "lab/docker-compose.yml has errors" "Run: docker compose -f lab/docker-compose.yml config"
  exit 1
fi

if [[ "${1:-}" == "--existing" ]]; then
  if [[ "$(compose port proxy 8080)" != "127.0.0.1:${PROXY_PORT}" ]]; then
    fail "Proxy port does not belong to this project" "Reset the lab."
    exit 1
  fi
else
  echo "Building multi-stage FastAPI image and starting Compose stack (may take ~30s first time)..."
  trap cleanup_stack EXIT
  if compose up -d --build --wait --wait-timeout 90; then
    pass "Compose stack built and reached healthy state"
  else
    fail "Compose stack failed to start or become healthy" "Check the logs below and whether the port is busy"
    exit 1
  fi
fi

UID_OUT="$(compose exec -T api id -u 2>&1 | tr -d '\r' || true)"
if [[ "${UID_OUT}" =~ ^[1-9][0-9]*$ ]]; then
  pass "api container runs as non-root user (uid=${UID_OUT})"
else
  fail "api container is running as root (uid=${UID_OUT})" "Ensure USER appuser is set in lab/Dockerfile."
fi

API_FILES="$(compose exec -T api ls -A /app)"
if grep -qF ".venv" <<< "${API_FILES}" || grep -qF ".git" <<< "${API_FILES}"; then
  fail "build context leaked .venv or .git into /app" "Check root .dockerignore."
else
  pass "image keeps .venv and .git out of /app"
fi

API_PORTS="$(compose port api 8000 2>/dev/null | tr -d '[:space:]' || true)"
if [[ -z "${API_PORTS}" || "${API_PORTS}" == ":0" ]]; then
  pass "api:8000 is private (no host port published directly)"
else
  fail "api:8000 should not be published on the host (${API_PORTS})" "Remove ports: from service api."
fi

HEALTH_RESP="$(curl --noproxy "*" --max-time 5 -sS -i "${PROXY_URL}/health" 2>&1 || true)"
if grep -qF "200 OK" <<< "${HEALTH_RESP}" \
  && grep -qiF "X-Forwarded-By: learn-devops-nginx" <<< "${HEALTH_RESP}" \
  && grep -qF '"status":"ok"' <<< "${HEALTH_RESP}"; then
  pass "Nginx forwards /health (200) and stamps X-Forwarded-By"
else
  fail "Nginx /health check failed" "Inspect lab/nginx.conf and Compose logs."
fi

"${PYTHON_BIN}" "${SCRIPT_DIR}/../../scripts/verify_tasks.py" "${PROXY_PORT}" || FAIL=1

SECRET_RESP="$(curl --noproxy "*" --max-time 5 -sS -i "${PROXY_URL}/secret?bypass=1" 2>&1 || true)"
if grep -qF "403 Forbidden" <<< "${SECRET_RESP}"; then
  pass "Nginx blocks /secret?bypass=1 with 403 Forbidden"
else
  fail "Nginx did not block /secret" "Check location rules in lab/nginx.conf."
fi

if [[ "${FAIL}" -ne 0 ]]; then
  echo ""
  echo "One or more checks failed. See troubleshooting.md for hints."
  exit 1
fi

if [[ "${1:-}" == "--existing" ]]; then
  echo "All Module 04 checks passed! Session remains active."
fi
