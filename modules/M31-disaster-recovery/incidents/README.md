# Incident drill

The backup contains two tasks. A separate journal confirms one more successful write. Which sequence recovers all acknowledged records?

Record the first symptom, your proposed action and the exact observation that would demonstrate recovery.

Read `scripts/recovery/database.py` and inspect the recovery report. Record the missing count immediately after snapshot restoration, the final unrecovered count and the elapsed time. A missing count of zero describes this dataset. It does not establish a time-based recovery point objective for a production system.
