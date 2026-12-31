# 06 · Pod — the smallest unit

## Objective

Create, inspect, exec into and delete pods; explain multi-container pods,
init containers, lifecycle phases and restart policy.

## Lecture

A **Pod** is one or more containers that share network (same IP, talk via
`localhost`) and can share volumes, always scheduled together on one node.
Usually one app container per pod; extra containers are helpers:
**sidecar** (log shipper, proxy — runs alongside), **init container** (runs
to completion first: migrations, wait-for-db), **ephemeral** (debug).
Pods are **cattle, not pets**: mortal, replaceable, IPs change. Never rely on
a pod name/IP; use Deployments + Services (next lessons). Pod phases:
Pending → Running → Succeeded/Failed; `CrashLoopBackOff` is a container
state (restarting with growing delay), not a phase.

Labels are key=value tags; selectors pick pods by labels. Almost everything
in Kubernetes (Service, Deployment, NetworkPolicy) finds pods via labels.

## Demo

```bash
kubectl apply -f modules/kubernetes-mastery/manifests/06-pod.yaml
kubectl get pod km-pod -o wide
kubectl logs km-pod
kubectl exec -it km-pod -- sh -c 'hostname; ip a | head; wget -qO- 127.0.0.1:8000'
kubectl describe pod km-pod | tail -20    # Events section
kubectl delete pod km-pod                 # gone forever: no controller owns it
```

## Break it / fix it

Apply `manifests/06-pod-broken.yaml` (bad image tag) → `ImagePullBackOff`;
`kubectl describe` Events show the pull error. Fix tag, re-apply. Then make
the command exit immediately (`command: ["false"]`) → CrashLoopBackOff;
`kubectl logs --previous` shows last run's output. These two states are 50%
of real debugging.

## Interview questions

1. *Why pod, not container, as unit?* Shared network/storage, co-scheduling,
   one IP, lifecycle together.
2. *Sidecar vs init container?* Sidecar runs alongside; init runs before, must succeed.
3. *Can two containers in a pod use same port?* No — shared network namespace.

## Checklist

- [ ] Created/logged/exec'd/deleted a pod; saw ImagePullBackOff + CrashLoop
- [ ] I know labels/selectors and pod phases
