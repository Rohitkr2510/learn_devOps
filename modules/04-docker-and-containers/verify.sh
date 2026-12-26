#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMPOSE_FILE="${SCRIPT_DIR}/lab/docker-compose.yml"
PROJECT_NAME="learn-devops-mod04"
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

cleanup_stack() {
  docker compose -p "${PROJECT_NAME}" -f "${COMPOSE_FILE}" down --volumes --remove-orphans >/dev/null 2>&1 || true
}
trap cleanup_stack EXIT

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

if docker compose -p "${PROJECT_NAME}" -f "${COMPOSE_FILE}" config --quiet; then
  pass "lab/docker-compose.yml syntax is valid"
else
  fail "lab/docker-compose.yml has errors" "Run: docker compose -f lab/docker-compose.yml config"
  exit 1
fi

echo "Building multi-stage FastAPI image and starting Compose stack (may take ~30s first time)..."
if docker compose -p "${PROJECT_NAME}" -f "${COMPOSE_FILE}" up -d --build --wait; then
  pass "Compose stack built and reached healthy state"
else
  fail "Compose stack failed to start or become healthy" "Run: docker compose -f lab/docker-compose.yml logs"
  exit 1
fi

UID_OUT="$(docker compose -p "${PROJECT_NAME}" -f "${COMPOSE_FILE}" exec -T api id -u 2>&1 | tr -d '\r' || true)"
if [[ -n "${UID_OUT}" && "${UID_OUT}" != "0" ]]; then
  pass "api container runs as non-root user (uid=${UID_OUT})"
else
  fail "api container is running as root (uid=${UID_OUT})" "Ensure USER appuser is set in lab/Dockerfile."
fi

API_FILES="$(docker compose -p "${PROJECT_NAME}" -f "${COMPOSE_FILE}" exec -T api ls -A /app 2>&1 || true)"
if grep -qF ".venv" <<< "${API_FILES}" || grep -qF ".git" <<< "${API_FILES}"; then
  fail "build context leaked .venv or .git into /app" "Check root .dockerignore."
else
  pass "image keeps .venv and .git out of /app"
fi

API_PORTS="$(docker compose -p "${PROJECT_NAME}" -f "${COMPOSE_FILE}" port api 8000 2>/dev/null | tr -d '[:space:]' || true)"
if [[ -z "${API_PORTS}" || "${API_PORTS}" == ":0" ]]; then
  pass "api:8000 is private (no host port published directly)"
else
  fail "api:8000 should not be published on the host (${API_PORTS})" "Remove ports: from service api."
fi

HEALTH_RESP="$(curl -sS -i "${PROXY_URL}/health" 2>&1 || true)"
if grep -qF "200 OK" <<< "${HEALTH_RESP}" \
  && grep -qiF "X-Forwarded-By: learn-devops-nginx" <<< "${HEALTH_RESP}" \
  && grep -qF '"status":"ok"' <<< "${HEALTH_RESP}"; then
  pass "Nginx forwards /health (200) and stamps X-Forwarded-By"
else
  fail "Nginx /health check failed" "Inspect lab/nginx.conf and Compose logs."
fi

POST_RESP="$(curl -sS -i -X POST "${PROXY_URL}/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title":"Containerize FastAPI"}' 2>&1 || true)"
if grep -qF "201 Created" <<< "${POST_RESP}" \
  && grep -qF '"title":"Containerize FastAPI"' <<< "${POST_RESP}"; then
  pass "Nginx forwards POST /tasks (201 Created)"
else
  fail "Nginx POST /tasks failed" "Check Compose logs for api and proxy."
fi

DEL_RESP="$(curl -sS -i -X DELETE "${PROXY_URL}/tasks/1" 2>&1 || true)"
if grep -qF "204 No Content" <<< "${DEL_RESP}" \
  && ! grep -qiF "Content-Length:" <<< "${DEL_RESP}"; then
  pass "Nginx forwards DELETE /tasks/1 (204, no Content-Length)"
else
  fail "Nginx DELETE /tasks/1 failed or returned Content-Length" "Inspect proxy response headers."
fi

SECRET_RESP="$(curl -sS -i "${PROXY_URL}/secret?bypass=1" 2>&1 || true)"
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

echo ""
echo "All Module 04 checks passed! Run 'bash cleanup.sh' when finished."
