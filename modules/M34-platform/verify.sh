#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if ! python3 ../../scripts/beginner.py "${1:-}"; then
    echo "[FAIL] Check the prediction and run ./devops setup from the repository root."
    exit 1
fi
