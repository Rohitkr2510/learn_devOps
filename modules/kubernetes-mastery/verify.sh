#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
fail=0
for f in lessons/*.md README.md interview-qa.md cheat-sheet.md; do
  [ -s "$f" ] || { echo "FAIL empty $f"; fail=1; }
done
python3 - <<'PY'
import glob, sys
try:
    import yaml
except ImportError:
    print("SKIP pyyaml not installed"); sys.exit(0)
bad=0
for f in sorted(glob.glob("manifests/**/*.yaml", recursive=True)):
    try:
        list(yaml.safe_load_all(open(f)))
    except Exception as e:
        print("FAIL yaml", f, e); bad=1
print("yaml manifests parsed" if not bad else "yaml failures")
sys.exit(bad)
PY
if command -v kubeconform >/dev/null; then
  kubeconform -summary -ignore-missing-schemas manifests/*.yaml
else echo "SKIP kubeconform not found (kubectl dry-run needs a live cluster for API discovery)"; fi
if command -v helm >/dev/null; then helm lint capstone && helm template km capstone >/dev/null && echo "OK helm lint+template"; else echo "SKIP helm not found"; fi
python3 -m py_compile manifests/docker-demo/app.py && echo "OK app.py compiles"
[ "$fail" = 0 ] && echo "[PASS] kubernetes-mastery static verification"
