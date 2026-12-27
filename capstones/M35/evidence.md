# Observed recovery timeline

This reference run used Ubuntu under Windows on 27 December 2026. It ran the persistent FastAPI task service against one private SQLite database. The traffic generator checked the full list of three acknowledged orders on every read.

| Elapsed seconds | Observation |
| ---: | --- |
| 1.30 | Three stable copies were ready and agreed on the orders. |
| 2.16 | One process was down. The candidate answered health requests and failed task reads. |
| 3.35 | The serving pool returned to three stable copies. |
| 4.10 | A task-read check blocked promotion of the same faulty candidate. |
| 4.10 | All 67 sampled reads succeeded. No orders were missing. |

The interval from detection to restored capacity was 1.19 seconds. The remaining stable process served the sampled traffic during rollback. A previous run also returned 67 successful reads and restored capacity in 1.33 seconds. These measurements cover the local test workload only.

## Follow-up

Keep the task-read check in the promotion gate. Rehearse the faulty candidate again after changes to routing or storage. A successful process health response alone would have admitted this release.
