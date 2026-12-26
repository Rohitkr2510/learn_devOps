#!/usr/bin/env python3
"""Scaffold a new zero-to-advanced module using the standard learn_devOps layout.

Example:
    python scripts/new_module.py 05 delivery "Delivery"
"""

from __future__ import annotations

import html
import json
import re
import shlex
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

    if not title or not title.isprintable():
        print("ERROR: provide a single printable title", file=sys.stderr)
        return 1
    if any(MODULES_DIR.glob(f"{number}-*")):
        print(f"ERROR: module number {number} already exists", file=sys.stderr)
        return 1
    target = MODULES_DIR / f"{number}-{slug}"
    shell_title = shlex.quote(title)
    (target / "lab").mkdir(parents=True)
    (target / "solution").mkdir(parents=True)

    metadata = {"id": number, "title": title, "tools": ["bash"], "ports": [],
                "timeout_seconds": 60, "memory_mib": 512, "cpu_seconds": 60, "draft": True}
    (target / "module.yaml").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    (target / "lab" / ".gitkeep").write_text("", encoding="utf-8")
    (target / "solution" / "README.md").write_text(
        f"# Module {number} reference solution\n\nTODO: Explain the fix, commands, expected output and safe cleanup.\n",
        encoding="utf-8",
    )

    (target / "README.md").write_text(
        f"""# Module {number}: {title}

> **Interactive Visual Walkthrough:** Open [slides.html](slides.html) in any browser for animated diagrams, commands, and expected outputs (works 100% offline).

## Why This Matters

TODO: Explain the real problem in 2-3 plain-English sentences using an everyday analogy.

## What You Will Build

TODO: Describe the exact artifact built with the evolving Python/FastAPI app.

## Prerequisites & Cost

- **Cost:** $0 (100% local)
- **Tools:** TODO

- **Previous lesson** — TODO
- **Hardware and ports** — TODO
- **Windows** — Use Ubuntu under Windows Subsystem for Linux 2. Linux and macOS learners can use Bash directly.

Start in the repository root.

```bash
cd modules/{number}-{slug}
pwd
```

The printed path should end in `modules/{number}-{slug}`.

## Big-Picture Diagram

```text
TODO: Draw how the app and lab components connect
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

## Independent Challenge

TODO: Give a new task, a measurable result and one failure to diagnose. Explain the solution in [the reference guide](solution/README.md).

## Verify & Clean Up

Run [verification](verify.sh) first. Save the error if it fails. [Cleanup](cleanup.sh) should be safe to repeat.

```bash
bash verify.sh
bash cleanup.sh
```

Expected result after implementation

```text
All Module {number} checks passed!
TODO: Show what cleanup removed.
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

echo "Verifying Module {number}" {shell_title}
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
check "No checks implemented yet. See troubleshooting.md." false

if [[ "${{FAIL}}" -ne 0 ]]; then
  echo "One or more checks failed. See troubleshooting.md for hints."
  exit 1
fi
echo "All Module {number} checks passed!"
""",
        encoding="utf-8",
    )

    (target / "cleanup.sh").write_text(
        f"""#!/usr/bin/env bash
set -euo pipefail

echo "Cleaning up Module {number}" {shell_title}
# TODO: Remove only resources explicitly created by this module.
echo "Nothing to clean up yet."
""",
        encoding="utf-8",
    )

    safe_title = html.escape(title)
    (target / "slides.html").write_text(
        f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Module {number}: {safe_title} — Interactive Slides</title>
  <style>
    :root {{ --bg:#0b1020; --surface:#121a30; --border:#2a3963; --text:#e8eefc; --muted:#9eb0da; --cyan:#38bdf8; --green:#34d399; }}
    * {{ box-sizing:border-box; }}
    html,body {{ margin:0; height:100%; background:var(--bg); color:var(--text); font-family:system-ui,sans-serif; overflow:hidden; }}
    .slide {{ position:absolute; inset:4rem 2rem; display:flex; flex-direction:column; justify-content:center; gap:1rem; max-width:980px; margin:0 auto; opacity:0; transform:translateX(32px); pointer-events:none; transition:.38s ease; }}
    .slide.active {{ opacity:1; transform:translateX(0); pointer-events:auto; }}
    .card {{ background:var(--surface); border:1px solid var(--border); border-radius:14px; padding:1rem 1.25rem; }}
    pre {{ background:#070b16; border:1px solid var(--border); border-radius:10px; padding:.9rem; overflow:auto; }}
    footer {{ position:fixed; bottom:0; left:0; right:0; display:flex; justify-content:space-between; padding:.8rem 1.25rem; border-top:1px solid var(--border); background:rgba(11,16,32,.9); }}
    button {{ cursor:pointer; background:#192442; color:var(--text); border:1px solid var(--border); border-radius:8px; padding:.45rem .9rem; font-weight:600; }}
    @media (prefers-reduced-motion: reduce) {{ .slide {{ transition:none; }} }}
  </style>
</head>
<body>
  <section class="slide active"><h1>Module {number}: {safe_title}</h1><p style="color:var(--muted)">TODO: Replace with hero summary and animated SVG diagram.</p></section>
  <section class="slide"><div class="card"><h2>Why This Matters</h2><p style="color:var(--muted)">TODO: Everyday analogy explaining the problem.</p></div></section>
  <section class="slide"><h2>Commands &amp; Expected Output</h2><pre># TODO: Add copy-pasteable commands + verified output</pre></section>
  <footer><button id="p">&larr; Prev</button><span id="c">1 / 3</span><button id="n">Next &rarr;</button></footer>
  <script>
    const s=[...document.querySelectorAll('.slide')]; let i=0;
    const go=(k)=>{{ i=Math.max(0,Math.min(s.length-1,k)); s.forEach((e,j)=>e.classList.toggle('active',j===i)); document.getElementById('c').textContent=`${{i+1}} / ${{s.length}}`; }};
    document.getElementById('p').onclick=()=>go(i-1); document.getElementById('n').onclick=()=>go(i+1);
    window.onkeydown=(e)=>{{ if(e.key==='ArrowRight'||e.key===' ') go(i+1); if(e.key==='ArrowLeft') go(i-1); }};
  </script>
</body>
</html>
""",
        encoding="utf-8",
    )

    print(f"[PASS] Scaffolded {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
