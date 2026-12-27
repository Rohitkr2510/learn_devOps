# Worked solution

Choose 3 · Every original task has one matching result after redelivery. A unique task number makes redelivery safe. Compare titles and counts after a second run.

After starting this session, run `./devops lab verify M33 --choice 3`. Expect `[PASS] Verified M33`.

The worker uses SQLite, a database stored in one file. We interrupt the second job after one committed result. While the dependency is unavailable the worker must leave five jobs pending. Restoring it lets the next run finish. This guarantee covers local database changes only.
