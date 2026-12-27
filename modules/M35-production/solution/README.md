# Worked solution · spoilers

Choose 1. Keep the ready copy serving and restore both failed copies to stable. Compare every order after rollback and block the faulty build with a task-read check.

From the repository root run `./devops lab start M35`, then `./devops lab verify M35 --choice 1`. Expect `[PASS] Verified M35`. Run `./devops lab stop M35` to remove the workspace.
