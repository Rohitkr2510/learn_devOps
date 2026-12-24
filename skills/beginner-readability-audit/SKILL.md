---
name: beginner-readability-audit
description: Audit documentation and lab guides to catch unexplained jargon, skipped steps, missing expected outputs, and OS traps for absolute beginners. Use during PR reviews or scheduled content checks.
---

# Beginner Readability Audit

Read the target Markdown file pretending you **learned what a terminal is yesterday**.

## Checklist

1. **Acronym & Jargon Check**
   - Flag every DevOps acronym not defined on first use or missing from `GLOSSARY.md`.
   - Flag unexplained buzzwords (for example: "idempotent", "ephemeral", "reconcile") without a plain-English gloss.
2. **Hidden-Step Check**
   - Flag commands missing a preceding `cd <path>`, prerequisite tool, or file path.
   - Flag any key command missing an **Expected Output** snippet.
3. **Cross-OS Trap Check**
   - Flag Bash-only commands (`chmod`, `sudo`, `export`, `head -n`) lacking a WSL2/macOS/Linux note when a beginner might be in Windows PowerShell.
4. **Safety & Cost Check**
   - Flag anything requiring a credit card or paid cloud account in default lab steps.
   - Flag hardcoded secrets, unpinned image tags (`:latest` where avoidable), or dangerous unguarded cleanup commands.
5. **Structure Check**
   - Confirm module links to `troubleshooting.md`, `verify.sh`, and `cleanup.sh`.

## Output Format

Group findings by severity:

- **Must Fix (blocks a beginner)**
- **Should Fix (reduces friction)**
- **Nice Polish**

Cite the exact file path, heading or line, why a beginner would get stuck, and a short copy-pasteable rewrite.
