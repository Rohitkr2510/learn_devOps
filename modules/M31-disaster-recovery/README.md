# M31 · Rebuild the application after data loss

Disaster recovery means getting the service and its records back after a failure. A recovery time objective (RTO) is the target time to restore service. A recovery point objective (RPO) is how much recent history the organization can afford to lose, expressed as time.

A green health check can mean that a process is running even if it has an empty database. In this exercise the recovery clock stops only after the application returns the expected records.

## Before you begin

Continue from M30. Use Bash from the repository root with Docker running. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Linux and macOS users can use Bash directly. Run `./devops prepare-recovery` once while online. Look for `[PASS] Recovery tools ready`. Use only the supplied practice data.

## Predict the outcome

The backup contains two tasks. A separate journal confirms one more successful write. Which sequence recovers all acknowledged records?

1. Restore only the snapshot
2. Restore the snapshot, replay the missing write once and compare all records
3. Launch an empty application and rely on the health check

Watch the [animated steps](slides.html). The commands in the illustrations describe the temporary lab. Use the launcher for the actual experiment.

## Read the evidence

The lab sends requests to the same FastAPI task service used earlier. It stores a backup and one acknowledged write outside the temporary database. It then removes its own application and database containers. The source repository, dashboard progress and other Docker projects stay separate.

**Record** · `2 saved + 1 journal entry`

Save a snapshot, then record a confirmed write in a separate temporary file before the simulated outage.

**Rebuild** · `new database · new login`

Remove only the labeled practice containers. Start a fresh database, reject the previous password and restore the archive.

**Recover** · `3 expected · 0 missing`

Start the application, replay the missing entry and compare all rows through the task service. Report elapsed recovery time.

## Run the exercise

In the learning dashboard choose **Security and recovery**, open this module and start the lab. Select one response and verify. The terminal path uses a separate session.

```bash
./devops lab start M31
```

Expect three choices and a session path. Replace N with your chosen number.

```bash
./devops lab verify M31 --choice N
```

Read the evidence before the final `[PASS] Verified M31` or retry hint. Each attempt uses disposable resources. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M31
```

Expect the session to be removed. Docker keeps the prepared images.

## Independent investigation

Read `scripts/recovery/database.py` and inspect the recovery report. Record the missing count immediately after snapshot restoration, the final unrecovered count and the elapsed time. A missing count of zero describes this dataset. It does not establish a time-based recovery point objective for a production system.

## Take it further

Set a practice recovery time target before running the exercise again. Compare the measured time with your target and identify which step you would investigate first. Explain how you would handle duplicate or reordered journal entries.

## Recovery checklist

From the repository root run `./devops recovery-drill` after preparation. Expect `[PASS] Recovery rehearsal` and a reports directory. Use this checklist to review the result.

1. Confirm the repaired image inventory includes FastAPI and psycopg.
2. Check that the reader stayed restricted through certificate rotation.
3. Compare the restored database with the source and verify the previous application login was rejected.
4. Identify the write that falls outside the backup. The drill uses one saved entry and a stable task number for this controlled replay.
5. Record the actual time, missing count before replay and final missing count. Escalate any mismatch before declaring recovery.

A live system would need durable journals, stable identifiers and an explicit policy for partial writes. This drill uses a fresh database and a single writer.
