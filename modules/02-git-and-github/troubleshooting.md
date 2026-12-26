# Troubleshooting — Module 02: Git & GitHub

## Break It & Fix It Drills

### Drill 1: Abort a Scary Merge Safely (`git merge --abort`)

If you ever start a merge and want to back out completely without losing anything:

```bash
git -C sandbox checkout -q -b temp-abort-drill
git -C sandbox checkout -q main
printf '%s\n' "Main line change" > sandbox/abort_test.txt
git -C sandbox add abort_test.txt && git -C sandbox commit -m "docs: main abort test"
git -C sandbox checkout -q temp-abort-drill
printf '%s\n' "Branch line change" > sandbox/abort_test.txt
git -C sandbox add abort_test.txt && git -C sandbox commit -m "docs: branch abort test"
git -C sandbox merge main || true
git -C sandbox merge --abort
git -C sandbox status
```

**Why it works:** `git merge --abort` restores every file cleanly to the exact state right before the merge started. *(Remember to run `bash cleanup.sh` when done!)*

### Drill 2: Rescue History With `git reflog`

Even if you accidentally switch branches or run a hard reset on a local commit, Git keeps a secret safety diary called **reflog** (for ~30–90 days locally):

```bash
git -C sandbox reflog -n 10
```

Look up the commit hash right before your mistake, then restore it safely with `git -C sandbox checkout -b rescue <commit-hash>`.

---

## Common Beginner Errors (Real Ones We Hit!)

- **Error:** `Author identity unknown — Please tell me who you are`  
  **Fix:** Set your name and email before committing:

  ```bash
  git config user.name "Your Name"
  git config user.email "you@example.com"
  ```

- **Warning:** `CRLF will be replaced by LF the next time Git touches it`  
  **Fix:** Harmless! That's our `.gitattributes` protecting Linux containers and Bash scripts from Windows line endings.

- **Error:** `You are in 'detached HEAD' state`  
  **Fix:** Don't panic — create a branch right where you are (`git checkout -b save-my-work`) or return to `main` (`git checkout main`).

- **Emergency:** "I accidentally committed a real API key / password!"  
  **Fix:** **Rotate/revoke the secret immediately** in the provider dashboard. Deleting the commit in a new commit does **not** remove it from Git history — treat any pushed secret as leaked.
