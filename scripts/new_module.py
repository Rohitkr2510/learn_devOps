#!/usr/bin/env python3
"""Scaffold a new zero-to-advanced module using the standard learn_devOps layout.

Example:
    python scripts/new_module.py 01 linux-and-shell "Linux & Shell"
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODULES_DIR = ROOT / "modules"


def main() -> int:
    if len(sys.argv) != 4:
        print("Usage: python scripts/new_module.py <NN> <slug> \"<Title>\"", file=sys.stderr)
        return 1

    number, slug, title = sys.argv[1].strip(), sys.argv[2].strip(), sys.argv[3].strip()
    if not re.fullmatch(r"\d{2}", number):
        print("ERROR: <NN> must be exactly two digits, e.g. 01", file=sys.stderr)
        return 1
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        print("ERROR: <slug> must be lowercase kebab-case, e.g. linux-and-shell", file=sys.stderr)
        return 1

    target = MODULES_DIR / f"{number}-{slug}"
    if target.exists():
        print(f"ERROR: module already exists: {target.relative_to(ROOT)}", file=sys.stderr)
        return 1

    (target / "lab").mkdir(parents=True)
    (target / "solution").mkdir(parents=True)

    (target / "lab" / ".gitkeep").write_text("", encoding="utf-8")
    (target / "solution" / ".gitkeep").write_text("", encoding="utf-8")

    (target / "README.md").write_text(
        f"""# Module {number}: {title}

## Why This Matters

TODO: Explain the real problem in 2-3 plain-English sentences using an everyday analogy.

## What You Will Build

TODO: Describe the exact artifact built with the evolving Python/FastAPI app.

## Prerequisites & Cost

- **Cost:** $0 (100% local)
- **Tools:** TODO

## Big-Picture Diagram

```text
TODO: Simple ASCII diagram
```

## Step-by-Step Build

### Step 1: TODO

```bash
# TODO: copy-pasteable command
```

Expected output:

```text
TODO
```

## Break It & Fix It

See [troubleshooting.md](troubleshooting.md) after completing the happy path.

## Verify & Clean Up

```bash
bash verify.sh
bash cleanup.sh
```

## New Words Added to `GLOSSARY.md`

- TODO
""",
        encoding="utf-8",
    )

    (target / "troubleshooting.md").write_text(
        f"""# Troubleshooting — Module {number}: {title}

## Break It & Fix It Drill

1. **Intentional Break:** TODO
2. **Symptom / Error:** TODO
3. **Why It Happened:** TODO
4. **How to Fix It:** TODO

## Common Beginner Errors

- **Error:** TODO  
  **Fix:** TODO
""",
        encoding="utf-8",
    )

    (target / "verify.sh").write_text(
        f"""#!/usr/bin/env bash
set -euo pipefail

echo "Verifying Module {number}: {title}"
FAIL=0

check() {{
  local label="$1"
  shift
  if "$@" >/dev/null 2>&1; then
    echo "[PASS] ${{label}}"
  else
    echo "[FAIL] ${{label}}"
    FAIL=1
  fi
}}

# TODO: Replace with real checks for this module
check "lab directory exists" test -d "lab"

if [[ "${{FAIL}}" -ne 0 ]]; then
  echo "One or more checks failed. See troubleshooting.md for hints."
  exit 1
fi
echo "All checks passed!"
""",
        encoding="utf-8",
    )

    (target / "cleanup.sh").write_text(
        f"""#!/usr/bin/env bash
set -euo pipefail

echo "Cleaning up Module {number}: {title}"
# TODO: Remove only resources explicitly created by this module.
echo "Nothing to clean up yet."
""",
        encoding="utf-8",
    )

    print(f"[PASS] Scaffolded {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
