# Practice sequence

## Guided

**Detect** · `Blocked synthetic secret`

A Trivy rule detects a deliberately fake marker in the practice settings. The scanner must reject that image first.

**Repair** · `COPY settings.txt /app/settings.txt`

Build a second image from the original clean base. The replacement file contains only an instruction to load the value at runtime.

**Inventory** · `CycloneDX library count`

Scan the repaired archive again and check that the inventory includes FastAPI and the PostgreSQL driver psycopg.

## Independent

Read `scripts/recovery/inventory.py`. Follow the path from the rejected settings file to the new image. Inspect `inventory.cdx.json` after the combined rehearsal. Search the components for fastapi and psycopg and record their versions.

## Advanced

Explain why deleting a sensitive file in a later image layer would be insufficient. For a real exposed credential, start by revoking or rotating it through your organization’s incident process.
