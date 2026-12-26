#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMPOSE_FILE="${SCRIPT_DIR}/lab/docker-compose.yml"
PROJECT_NAME="learn-devops-mod04"

# The smoke runner owns an isolated project and must leave the learner stack alone.
if [[ -n "${SMOKE_SUFFIX:-}" ]]; then
  [[ "$SMOKE_SUFFIX" =~ ^[a-z0-9_]+$ ]] || exit 1
  PROJECT_NAME+="-smoke-$SMOKE_SUFFIX"
fi

echo "Cleaning up Module 04: Docker & Containers"

if ! command -v docker >/dev/null 2>&1; then
  echo "[FAIL] Docker is missing. Open the terminal where you started the lab."
  exit 1
fi

# Remove only this module's containers and network (never docker system prune!)
if ! docker info >/dev/null 2>&1; then
  echo "[FAIL] Start Docker and retry cleanup." >&2
  exit 1
fi
docker compose -p "${PROJECT_NAME}" -f "${COMPOSE_FILE}" down
echo "Module 04 Compose stack cleaned up."
