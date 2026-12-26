# Worked repair

Choose 3 · Restore the previous application image and keep the database. After changing only the application version, compare the response against the original record.

After starting this lab, run `./devops lab verify M17 --choice 3`. Expect `[PASS] Verified M17`.

A rollback repairs application behaviour. Data compatibility still matters. Check saved rows before declaring recovery.
