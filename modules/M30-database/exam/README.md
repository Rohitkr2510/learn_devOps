# Independent check

Three records appear on the standby. What would prove the backup is usable?

1. Trust the replica without restoring
2. Compare only the number of rows
3. Restore into a fresh database and compare every ordered record

Use Bash from the repository root with Docker running. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Linux and macOS users can use Bash directly. Run `./devops prepare-recovery` once while online. Look for `[PASS] Recovery tools ready`. Use only the supplied practice data. Run `bash modules/M30-database/exam/check.sh N` with your prediction in place of N. Look for `[PASS] M30`.

Design an additional check for the next generated task number. Consider what would happen if the restored rows were correct but the counter restarted at one.
