#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMPOSE_FILE="${SCRIPT_DIR}/lab/docker-compose.yml"
PROJECT_NAME="learn-devops-mod04"

echo "Cleaning up Module 04: Docker & Containers"

if ! command -v docker >/dev/null 2>&1; then
  echo "Nothing to clean up (docker CLI not found in this shell)."
  exit 0
fi

# Remove only this module's containers, networks, and volumes (never docker system prune!)
docker compose -p "${PROJECT_NAME}" -f "${COMPOSE_FILE}" down --volumes --remove-orphans
echo "Module 04 Compose stack cleaned up."
