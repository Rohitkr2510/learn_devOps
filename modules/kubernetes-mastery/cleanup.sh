#!/usr/bin/env bash
set -euo pipefail
kubectl delete namespace km --ignore-not-found || true
kind delete cluster --name km || true
echo "Cleaned: namespace km (if any) and Kind cluster km (if any)"
