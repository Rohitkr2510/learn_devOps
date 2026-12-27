# Worked solution

Choose 3 · Restore into a fresh database and compare every ordered record. Restore on a third instance. Compare task numbers and titles in a stable order with the primary.

After starting this session, run `./devops lab verify M30 --choice 3`. Expect `[PASS] Verified M30`.

The exercise creates a primary database, a read-only standby and a separate restore destination on a private network. A restricted replication login initializes the standby. A third task is inserted after streaming starts. Seeing that task on the standby proves that it followed a later change.
