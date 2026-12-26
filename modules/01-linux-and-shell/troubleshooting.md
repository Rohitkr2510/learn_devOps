# Troubleshooting — Module 01: Linux & Shell

## Break It & Fix It Drills

### Drill 1: Pass a Missing Log File

1. **Intentional Break:**

   ```bash
   bash lab/analyze_logs.sh does-not-exist.log
   echo "Exit code: $?"
   ```

2. **Expected Symptom:**

   ```text
   ERROR: Log file not found: does-not-exist.log
   Hint: Pass a real file path, e.g. bash lab/analyze_logs.sh lab/sample_app.log
   Exit code: 1
   ```

3. **Why It Matters:** Every good DevOps script checks its inputs and exits with a **non-zero exit code** (`1`) on failure — that is how CI/CD pipelines know a step failed!
4. **How to Fix It:** Pass a valid file (`bash lab/analyze_logs.sh lab/sample_app.log`) and confirm `echo $?` prints `0`.

### Drill 2: Run Without `bash` (`Permission denied`)

1. **Intentional Break (on Linux/macOS/WSL2):**

   ```bash
   ./lab/analyze_logs.sh
   ```

2. **Symptom:** `bash: ./lab/analyze_logs.sh: Permission denied`
3. **Why It Happened:** On Linux/macOS, scripts are not executable until you explicitly grant execute permission with `chmod`.
4. **How to Fix It:**

   ```bash
   chmod +x lab/analyze_logs.sh
   ./lab/analyze_logs.sh
   ```

   *(On Windows Git Bash, permissions are emulated — `bash lab/analyze_logs.sh` always works reliably everywhere.)*

---

## Common Beginner Errors

- **Error:** `$'\r': command not found`  
  **Why:** The script has Windows **CRLF** (`\r\n`) line endings instead of Linux **LF** (`\n`).  
  **Fix:** Our `.gitattributes` forces LF automatically on checkout. In VS Code, click **CRLF** in the bottom-right status bar → switch to **LF** → save.

- **Error:** `grep` / `awk` / `wc` not recognized  
  **Why:** You ran the command in Windows PowerShell or Command Prompt instead of Bash.  
  **Fix:** Open **Git Bash**, **WSL2**, or **GitHub Codespaces**.

- **Error:** `backups/` appears in `git status`  
  **Why:** You removed or changed the `modules/*/backups/` rule in `.gitignore`.  
  **Fix:** Run `bash cleanup.sh` to delete local test backups and confirm `modules/*/backups/` stays in `.gitignore`.

- **ShellCheck warning `[SC2337]` / `SIGPIPE (exit 141)`:** `In pipefail mode, the exit code of grep -q is subject to a race` (and `| head -n 3` can also kill `sort` on large logs!)  
  **Why:** `grep -q` and `head` exit as soon as they finish, closing the pipe early and sending `SIGPIPE` to the left side of `|` under `set -o pipefail`.  
  **Fix:** Use a Bash here-string (`grep -qF "text" <<< "${VAR}"`) instead of piping, and use `awk 'NR <= 3'` (which drains remaining input cleanly) instead of `| head -n 3`.
