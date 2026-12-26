# Worked repair

Choose 3 · Keep Git unchanged and observe self-healing. Argo CD restores the chart image and the rollout completes against the same Git revision.

After starting this lab, run `./devops lab verify M23 --choice 3`. Expect `[PASS] Verified M23`.

Self-healing follows Git. A bad desired state requires a reviewed change or revert in the repository.
