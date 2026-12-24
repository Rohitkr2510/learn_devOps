#!/usr/bin/env python3
"""Validate repo Agent Skills (agentskills.io SKILL.md format) with basic safety checks.

Uses only the Python standard library so zero pip installs are required.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

NAME_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")

RISKY_PATTERNS = [
    (re.compile(r"ignore\s+previous\s+instructions", re.IGNORECASE), "possible prompt injection"),
    (re.compile(r"curl\s+[^|\n]+\|\s*(?:sh|bash)", re.IGNORECASE), "piped curl-to-shell command"),
    (re.compile(r"wget\s+[^|\n]+\|\s*(?:sh|bash)", re.IGNORECASE), "piped wget-to-shell command"),
    (re.compile(r"rm\s+-rf\s+/(?:\s|$)", re.IGNORECASE), "dangerous root rm -rf"),
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "possible hardcoded GitHub token"),
    (re.compile(r"AIza[0-9A-Za-z\-_]{30,}"), "possible hardcoded Google API key"),
]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str] | None:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None

    meta: dict[str, str] = {}
    for raw in lines[1:end_idx]:
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in raw:
            continue
        key, val = raw.split(":", 1)
        meta[key.strip()] = val.strip().strip('"').strip("'")
    body = "\n".join(lines[end_idx + 1 :])
    return meta, body


def validate_skill_file(skill_md: Path) -> list[str]:
    errors: list[str] = []
    rel = skill_md.relative_to(ROOT)
    content = skill_md.read_text(encoding="utf-8")

    parsed = parse_frontmatter(content)
    if parsed is None:
        return [f"{rel}: missing or malformed YAML frontmatter (--- ... ---)"]

    meta, body = parsed
    name = meta.get("name", "")
    description = meta.get("description", "")

    if not name:
        errors.append(f"{rel}: missing required 'name' field")
    else:
        if not NAME_RE.match(name) or "--" in name:
            errors.append(
                f"{rel}: invalid 'name' '{name}' (lowercase a-z, 0-9, single hyphens, 1-64 chars)"
            )
        if name != skill_md.parent.name:
            errors.append(
                f"{rel}: 'name' ('{name}') should match folder name ('{skill_md.parent.name}')"
            )

    if not description:
        errors.append(f"{rel}: missing required 'description' field")
    elif len(description) > 1024:
        errors.append(f"{rel}: 'description' exceeds 1024 characters ({len(description)})")

    if len(body.strip()) < 40:
        errors.append(f"{rel}: markdown instruction body is unexpectedly short")

    for pattern, reason in RISKY_PATTERNS:
        if pattern.search(content):
            errors.append(f"{rel}: flagged by safety check ({reason})")

    return errors


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print(f"ERROR: skills directory not found at {SKILLS_DIR}", file=sys.stderr)
        return 1

    skill_files = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    if not skill_files:
        print("ERROR: no skills/*/SKILL.md files found", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    for path in skill_files:
        all_errors.extend(validate_skill_file(path))

    if all_errors:
        print("Skill validation FAILED:")
        for err in all_errors:
            print(f"  - {err}")
        return 1

    print(f"[PASS] Validated {len(skill_files)} skill file(s) with 0 errors:")
    for path in skill_files:
        print(f"  - {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
