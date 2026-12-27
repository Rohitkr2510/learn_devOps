# M31 independent examination

Complete the [lesson prerequisites](../README.md). From the repository root in Bash run `./devops exam start M31` or select M31 on the dashboard under **Exams**. On Windows use Ubuntu. Expect six prompts followed by the practical check and a score out of 100.

Run `./devops exam progress` to inspect your saved result. See the [scoring guide](../../../exams/README.md) for the safety checks and retry rules.

## Optional practice

The backup contains two tasks. A separate journal confirms one more successful write. Which sequence recovers all acknowledged records?

1. Restore only the snapshot
2. Restore the snapshot, replay the missing write once and compare all records
3. Launch an empty application and rely on the health check

Use Bash from the repository root with Docker running. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Linux and macOS users can use Bash directly. Run `./devops prepare-recovery` once while online. Look for `[PASS] Recovery tools ready`. Use only the supplied practice data. Run `bash modules/M31-disaster-recovery/exam/check.sh N` with your prediction in place of N. Look for `[PASS] M31`.

Set a practice recovery time target before running the exercise again. Compare the measured time with your target and identify which step you would investigate first. Explain how you would handle duplicate or reordered journal entries.
