# Agent Skills & Frameworks (`skills/`)

This folder gives AI coding assistants (Antigravity, Claude Code, Codex CLI, Cursor, Gemini CLI, GitHub Copilot) consistent, beginner-first habits when working inside `learn_devOps`.

## Why We Do NOT Dump "All Skills From GitHub" Into This Repo

1. **Supply-chain safety:** Random third-party `SKILL.md` files and scripts can contain prompt injections or dangerous commands.
2. **Licensing:** Many public repos restrict redistribution. Linking and tracking them in `skills-manifest.yaml` respects every author's license.
3. **Clarity & context efficiency:** Too many overlapping skills confuse AI assistants and overwhelm beginners.

Instead, we use a **3-tier curated setup**:

| Tier | What It Is | Where It Lives |
| :--- | :--- | :--- |
| **Tier 1** | Workflow & review frameworks (`obra/superpowers`, GSD patterns, CodeRabbit) | Optional personal install below + `.coderabbit.yaml` + `AGENTS.md` |
| **Tier 2** | 5 custom `learn_devOps` skills + pinned external DevOps references | `skills/*/SKILL.md` + [skills-manifest.yaml](skills-manifest.yaml) |
| **Tier 3** | Curated links to major Awesome Skills ecosystems | [AWESOME-INDEX.md](AWESOME-INDEX.md) |

---

## Our 5 Custom Repository Skills (`agentskills.io` Standard)

| Skill | Use When... |
| :--- | :--- |
| [devops-lesson-author](devops-lesson-author/SKILL.md) | Creating or rewriting any module lesson for zero-experience learners |
| [devops-tutor](devops-tutor/SKILL.md) | Learning a lab hands-on with AI coaching (hints before full answers) |
| [beginner-readability-audit](beginner-readability-audit/SKILL.md) | Reviewing docs for jargon, skipped steps, or missing OS notes |
| [lab-verifier](lab-verifier/SKILL.md) | Testing commands and writing safe `verify.sh` / `cleanup.sh` scripts |
| [repo-freshness-reviewer](repo-freshness-reviewer/SKILL.md) | Checking outdated versions, deprecated flags, pinned SHAs, and links |

Run the validator anytime after editing a skill:

```bash
python3 scripts/validate_skills.py
```

---

## Optional: Installing Tier 1 Frameworks in Your Own Tool

> Always review upstream READMEs and licenses before installing third-party plugins or running `npx` commands.

### 1. Superpowers (`obra/superpowers`)

Enforces brainstorming → spec → planning → TDD → systematic debugging → verification before claiming done.

- **Repo:** <https://github.com/obra/superpowers>
- **Claude Code (from repo README):**

  ```text
  /plugin marketplace add obra/superpowers-marketplace
  /plugin install superpowers@superpowers
  ```

- Even without installing the plugin, `AGENTS.md` already adopts Superpowers' core discipline for everyone in this repo.

### 2. GSD — Get Shit Done (Context-Engineering Workflow)

Prevents "context rot" across long sessions using persistent Markdown files. This repo **already uses GSD's file pattern** natively:

- `PROJECT.md` — mission & locked decisions
- `ROADMAP.md` — phased milestones
- `STATE.md` — current progress & exact next step

If you also want the optional CLI workflow in Claude Code, check the active community-maintained repos (such as the `open-gsd` organization on GitHub) or upstream `get-shit-done-cc` package docs before installing.

### 3. CodeRabbit (Already Configured!)

- **Config:** [../.coderabbit.yaml](../.coderabbit.yaml)
- **GitHub App (free for public repos):** <https://github.com/marketplace/coderabbitai>
- Ask `@coderabbitai` directly inside any PR comment thread for explanations or targeted fixes.

### 4. External DevOps Skill Packs

See [skills-manifest.yaml](skills-manifest.yaml) for pinned upstream DevOps references (`arjunprabhulal/devops-skills`, `NotHarshhaa/devops-skills`, `anthropics/skills`) and [AWESOME-INDEX.md](AWESOME-INDEX.md) for broader discovery.
