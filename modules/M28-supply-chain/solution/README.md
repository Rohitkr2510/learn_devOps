# Worked solution

Choose 2 · Rebuild from a clean base without the marker and rescan. Scan the repaired archive again and check that the inventory includes FastAPI and the PostgreSQL driver psycopg.

After starting this session, run `./devops lab verify M28 --choice 2`. Expect `[PASS] Verified M28`.

The launcher builds and exports two disposable Docker images. The scanner sees only a read-only practice directory and runs without a network connection. The first scan is a positive control. If it fails to find the known marker, a clean second result would prove very little.
