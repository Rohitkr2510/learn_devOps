# M30 independent examination

Complete the [lesson prerequisites](../README.md). From the repository root in Bash run `./devops exam start M30` or select M30 on the dashboard under **Exams**. On Windows use Ubuntu. Expect six prompts followed by the practical check and a score out of 100.

Run `./devops exam progress` to inspect your saved result. See the [scoring guide](../../../exams/README.md) for the safety checks and retry rules.

## Optional practice

Three records appear on the standby. What would prove the backup is usable?

1. Trust the replica without restoring
2. Compare only the number of rows
3. Restore into a fresh database and compare every ordered record

Use Bash from the repository root with Docker running. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Linux and macOS users can use Bash directly. Run `./devops prepare-recovery` once while online. Look for `[PASS] Recovery tools ready`. Use only the supplied practice data. Run `bash modules/M30-database/exam/check.sh N` with your prediction in place of N. Look for `[PASS] M30`.

Design an additional check for the next generated task number. Consider what would happen if the restored rows were correct but the counter restarted at one.
