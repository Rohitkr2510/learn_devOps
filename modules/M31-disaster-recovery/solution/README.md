# Worked solution

Choose 2 · Restore the snapshot, replay the missing write once and compare all records. Start the application, replay the missing entry and compare all rows through the task service. Report elapsed recovery time.

After starting this session, run `./devops lab verify M31 --choice 2`. Expect `[PASS] Verified M31`.

The lab sends requests to the same FastAPI task service used earlier. It stores a backup and one acknowledged write outside the temporary database. It then removes its own application and database containers. The source repository, dashboard progress and other Docker projects stay separate.
