# 07 · ReplicaSet, Deployment, rolling updates & rollback

## Objective

Deploy an app that self-heals, scales, updates with zero downtime, and rolls back.

## Lecture

**ReplicaSet** keeps N identical pods running (selector + template + replicas).
You rarely create it directly. **Deployment** manages ReplicaSets and adds:
rolling updates (new RS scales up as old scales down), rollback history,
pause/resume. `strategy.rollingUpdate.maxSurge/maxUnavailable` control speed
vs safety: `maxUnavailable: 0` = never drop below desired ready count.
Readiness probes gate traffic to new pods, so a bad new version never
receives traffic and the rollout stalls instead of breaking users — then
`kubectl rollout undo` returns to previous RS. Other workload kinds:
**StatefulSet** (stable identity/storage: databases), **DaemonSet** (one pod
per node: log/monitoring agents), **Job/CronJob** (run-to-completion/scheduled).

```mermaid
flowchart TB
  D[Deployment: replicas=3, image v2] --> RS2[ReplicaSet v2: 3 pods]
  D -.-> RS1[ReplicaSet v1: 0 pods, kept for rollback]
  RS2 --> P1[pod] & P2[pod] & P3[pod]
```

## Demo

```bash
kubectl apply -f modules/kubernetes-mastery/manifests/07-deployment.yaml
kubectl get deploy,rs,pods -l app=km-web
kubectl delete pod -l app=km-web --field-selector=status.phase=Running | head -1
kubectl get pods -l app=km-web -w        # replacement appears (Ctrl-C)
kubectl scale deploy/km-web --replicas=5
kubectl set image deploy/km-web web=nginx:1.27-alpine
kubectl rollout status deploy/km-web
kubectl rollout history deploy/km-web
kubectl rollout undo deploy/km-web       # back to previous image
```

## Break it / fix it

Set image to `nginx:doesnotexist` → rollout stalls, old pods keep serving
(maxUnavailable 0). `rollout status` times out, `describe` shows pull error.
Fix by `rollout undo`. Interview gold: explain why users saw no downtime.

## Interview questions

1. *Deployment vs ReplicaSet vs Pod?* Deployment manages RS revisions; RS
   maintains count; Pod runs containers.
2. *How does rolling update avoid downtime?* Surge/unavailable limits +
   readiness gates + old RS kept until new is healthy.
3. *When StatefulSet/DaemonSet/Job?* Stable identity / per-node / batch.

## Checklist

- [ ] Killed a pod, watched replacement; scaled; updated; rolled back
- [ ] I can explain maxSurge/maxUnavailable with an example
