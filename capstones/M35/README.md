# Production recovery runbook

You are responsible for an order service during a release. Keep acknowledged orders readable. Use only the disposable local service. This models a production incident on one computer. It cannot demonstrate availability across separate machines or a database outage.

## Prepare

Follow the [shared setup](../README.md). Complete [M34](../../modules/M34-platform/README.md) first. Confirm `./devops doctor` prints `[PASS] M35`. Save a copy of the [incident report](report.md) for your notes. Predict the number of serving replicas if two of three copies fail.

## Independent response

1. In Bash at the repository root run `./devops lab start M35`. Expect three response options.
2. Choose which copies can accept traffic. Run `./devops lab verify M35 --choice N` using your option number. Watch the elapsed times and the task-read check. If a gate fails, record the reason and retry.
3. Run `./devops lab stop M35`. Expect the session to be removed. Complete the [M35 deployment exam](../../modules/M35-production/exam/README.md) without using the reference below.

## Reproduce the reference recovery

Run `./devops capstone M35`. The following steps run automatically. Follow them in the printed timeline.

1. Deploy three stable copies using the local template. Create three orders and compare each copy with the acknowledged records. Stop on any mismatch.
2. Begin repeated reads. Drain two copies, keeping one stable copy in service. Stop one process and deploy a candidate that answers health requests but returns status 503 on task reads.
3. Check both failures before intervening. Restore the stopped service and roll the candidate back to the stable version. Admit traffic only after all three copies pass task reads.
4. Repeat the bad deployment outside the serving pool. Verify that the new task-read gate refuses promotion.
5. Compare the entire order list across all three copies, then stop the traffic generator and close the private processes. If a read failed, an order differs or a process remains active, keep the incident open.

Expected final evidence includes these lines. Elapsed times, read counts and paths vary.

```text
Rolled back to stable with three ready replicas
Preventive task-read gate rejected the same release before promotion
Failed reads 0. Missing orders 0.
[PASS] Capstone M35
```

Use the printed timeline file to finish your report. Report the interval between detection and restored readiness separately from customer downtime. Zero failed samples describes only the sampled requests. Run the command again and compare the two independent timelines. Compare your observations with the [recorded reference run](evidence.md).
