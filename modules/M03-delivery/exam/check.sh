#!/usr/bin/env bash
set -eu
bash "$(dirname "$0")/../verify.sh" "${1:-}"
