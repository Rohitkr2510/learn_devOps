# Practice sequence

## Guided

**Record** · `2 saved + 1 journal entry`

Save a snapshot, then record a confirmed write in a separate temporary file before the simulated outage.

**Rebuild** · `new database · new login`

Remove only the labeled practice containers. Start a fresh database, reject the previous password and restore the archive.

**Recover** · `3 expected · 0 missing`

Start the application, replay the missing entry and compare all rows through the task service. Report elapsed recovery time.

## Independent

Read `scripts/recovery/database.py` and inspect the recovery report. Record the missing count immediately after snapshot restoration, the final unrecovered count and the elapsed time. A missing count of zero describes this dataset. It does not establish a time-based recovery point objective for a production system.

## Advanced

Set a practice recovery time target before running the exercise again. Compare the measured time with your target and identify which step you would investigate first. Explain how you would handle duplicate or reordered journal entries.
