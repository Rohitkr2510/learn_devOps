# Worked solution · spoilers

Choose 2. Give each instance its own database and port. Check both removal and continued access to the original record.

From the repository root run `./devops lab start M34`, then `./devops lab verify M34 --choice 2`. Expect `[PASS] Verified M34`. Run `./devops lab stop M34` to remove the workspace.
