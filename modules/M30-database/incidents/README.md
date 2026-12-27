# Incident drill

Three records appear on the standby. What would prove the backup is usable?

Record the first symptom, your proposed action and the exact observation that would demonstrate recovery.

Read `scripts/recovery/database.py`. Find the query that sorts rows by task number. Try the count-only choice. The lab changes a title in the disposable restored copy while leaving its count unchanged. Explain why the comparison rejects it.
