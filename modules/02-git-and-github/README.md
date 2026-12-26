# Module 02: Git & GitHub

> **Interactive Visual Walkthrough:** Open [slides.html](slides.html) in any browser for an animated commit graph, 4-zone Git flow, step-by-step merge-conflict simulator, and `git revert` walkthrough (works 100% offline).

## Why This Matters

Imagine writing an essay with a teammate by emailing `final_v2_REALLY_FINAL.docx` back and forth — eventually someone overwrites the other person's paragraph! **Git** is a time-machine notebook that saves every snapshot safely on **branches**, and **GitHub** adds Pull Requests, code reviews, and automated checks on top. You already used this real workflow for PR #1, PR #2, and PR #3!

## What You Will Build

An isolated local practice script ([lab/git_practice.sh](lab/git_practice.sh)) that builds a safe throwaway Git repository inside `modules/02-git-and-github/sandbox/` *(never touches `learn_devOps`'s real history!)* and walks through:

1. Creating a **branch** (`feat/add-git`) with **Conventional Commits** (`feat:`, `docs:`, `fix:`)
2. Triggering a **real merge conflict** on purpose and seeing `<<<<<<<`, `=======`, `>>>>>>>` markers
3. Resolving the conflict cleanly by keeping **both** edits and completing a **merge commit**
4. Safely undoing a bad commit with **`git revert`** (creating a new undo commit instead of erasing history!)

> **Bonus practice:** In `modules/02-git-and-github/README.md` we also note how `gh` (GitHub CLI) lets you inspect PRs from the terminal — totally optional for `$0` learning.

## Prerequisites & Cost

- **Cost:** $0 (100% local)
- **Tools:** Git + Bash (**Git Bash**, **WSL2**, **macOS**, **Linux**, or **GitHub Codespaces**)

## Big-Picture Diagram

```text
main:         A ─── C ─── M (merge resolved) ─── B (bad) ─── R (revert B)
               \         /
feat/add-git:   ─── G ──┘
```

*(Notice `git revert` does **not** erase `B` — it adds `R`, which safely undoes `B` without breaking anyone else's copy of `main`!)*

## Step-by-Step Run

Move into Module 02 from the repository root:

```bash
cd modules/02-git-and-github
```

### Step 1: Run the Isolated Git Conflict & Revert Lab

The lab recreates its own `sandbox/` on every run. Keep your own work elsewhere. If you see `Unrecognized sandbox`, move the existing folder somewhere safe, even if it came from an earlier version of the lesson.

What this does: creates `sandbox/`, builds two conflicting edits, prints the conflict markers, resolves them, commits a bad change, and safely reverts it.

```bash
bash lab/git_practice.sh
```

Expected output (commit hashes will differ):

```text
=== Expected Merge Conflict Markers ===
<<<<<<< HEAD
Welcome to learn_devOps — ship safely via PRs!
=======
Welcome to learn_devOps — learning Git branches!
>>>>>>> feat/add-git

=== Final Resolved notes.txt ===
Welcome to learn_devOps — learning Git branches and shipping via PRs!

=== Commit Graph (notice merge + revert!) ===
* xxxxxxx (HEAD -> main) Revert "fix: temporary bad change to practice revert"
* xxxxxxx fix: temporary bad change to practice revert
*   xxxxxxx Merge branch 'feat/add-git'
|\
| * xxxxxxx (feat/add-git) feat: mention Git branches in greeting
* | xxxxxxx docs: mention PR workflow in greeting
|/
* xxxxxxx feat: add initial notes.txt
```

### Step 2: Inspect the Sandbox Yourself

Try classic everyday Git commands against `sandbox` using `-C` (no `cd` needed!):

```bash
git -C sandbox status
git -C sandbox diff HEAD~1 HEAD
git -C sandbox reflog -n 5
```

Expected output (commit hashes will differ):

```text
On branch main
nothing to commit, working tree clean

diff --git a/notes.txt b/notes.txt
...
-Accidental typo line

xxxxxxx HEAD@{0}: revert: Revert "fix: temporary bad change to practice revert"
xxxxxxx HEAD@{1}: commit: fix: temporary bad change to practice revert
xxxxxxx HEAD@{2}: commit (merge): Merge branch 'feat/add-git'
xxxxxxx HEAD@{3}: commit: docs: mention PR workflow in greeting
xxxxxxx HEAD@{4}: checkout: moving from feat/add-git to main
```

- `status` confirms no leftover uncommitted files.
- `diff HEAD~1 HEAD` shows `-Accidental typo line` — proof that `git revert` removed the bad line.
- `reflog -n 5` shows the exact sequence of recent `HEAD` movements so you can recover from mistakes.

- **Windows Git Bash / WSL2 / macOS / Linux:** All commands above work identically!
- **Windows PowerShell:** The `git -C ...` commands work in PowerShell too, while `bash` scripts require Git Bash, WSL2, or Codespaces.

### Step 3: Conventional Commits Cheat Sheet

| Prefix | When to Use | Example |
| :--- | :--- | :--- |
| `feat:` | New feature or lab | `feat(module-02): add Git & GitHub lab` |
| `fix:` | Bug fix | `fix(app): guard task ID allocation with lock` |
| `docs:` | Documentation-only change | `docs: explain Git Bash venv activation` |
| `chore:` | Config, deps, or maintenance | `chore(devcontainer): bump docker-in-docker to v4` |

## Break It & Fix It

See [troubleshooting.md](troubleshooting.md) for two safe rescue drills (`git merge --abort` and `git reflog`) plus real errors we actually hit while building this repo!

## Verify & Clean Up

From this module folder, run [verification](verify.sh) and then [cleanup](cleanup.sh). See the [local setup guide](../../00-start-here/03-setup-local.md) if a tool is missing.

```bash
bash verify.sh
bash cleanup.sh
```

- `bash verify.sh` runs **10 automated checks** verifying syntax, removed conflict markers, merged text, revert commit, Conventional Commits, and a clean working tree.
- `bash cleanup.sh` safely deletes **only** `modules/02-git-and-github/sandbox/` (safe to run twice!).

## New Words Added to `GLOSSARY.md`

- **Branch**, **Conventional Commits**, **git reflog**, **git revert**, **Merge Conflict**
