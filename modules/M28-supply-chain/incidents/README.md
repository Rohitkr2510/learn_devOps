# Incident drill

A practice image contains a fake credential. How should you prepare a release?

Record the first symptom, your proposed action and the exact observation that would demonstrate recovery.

Read `scripts/recovery/inventory.py`. Follow the path from the rejected settings file to the new image. Inspect `inventory.cdx.json` after the combined rehearsal. Search the components for fastapi and psycopg and record their versions.
