#!/usr/bin/env bash
# Inspect HTTP requests, headers, status codes, and reverse proxy behavior.
# Usage: bash lab/inspect_http.sh [proxy_url]

set -euo pipefail

PROXY_URL="${1:-http://127.0.0.1:8080}"

echo "=== 1. Health via Reverse Proxy (look for X-Forwarded-By!) ==="
curl -sS -i "${PROXY_URL}/health"
echo ""
echo ""

echo "=== 2. Create Task via Reverse Proxy (expect 201 Created) ==="
curl -sS -i -X POST "${PROXY_URL}/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title":"Learn Networking"}'
echo ""
echo ""

echo "=== 3. Blocked Route via Reverse Proxy (expect 403 Forbidden) ==="
curl -sS -i "${PROXY_URL}/secret"
echo ""
echo ""

echo "=== 4. Missing Route Forwarded to FastAPI (expect 404 Not Found) ==="
curl -sS -i "${PROXY_URL}/does-not-exist"
echo ""
