#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
project="practice-$(python3 -c 'import uuid;print(uuid.uuid4().hex)')"
stack() {
  docker compose -p "$project" "$@"
}
cleanup() {
  stack down -v --rmi local
}
trap cleanup EXIT
stack up --build -d --wait --wait-timeout 90
address=$(stack port site 8080)
curl --noproxy '*' -fsS "http://$address/" | grep 'Task notebook'
saved=$(curl --noproxy '*' -fsS "http://$address/tasks" -H 'Content-Type: application/json' -d '{"title":"check restart"}')
echo "$saved"
stack down
stack up --no-build --pull never -d --wait --wait-timeout 90
address=$(stack port site 8080)
curl --noproxy '*' -fsS "http://$address/tasks" | python3 -c '
import json, sys
if json.load(sys.stdin) != [json.loads(sys.argv[1])]:
    raise SystemExit("Saved row changed")
print("[PASS] PostgreSQL task survived stack recreation")
' "$saved"
