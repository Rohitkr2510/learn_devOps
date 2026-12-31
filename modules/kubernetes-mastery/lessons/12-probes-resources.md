# 12 · Probes, resource requests/limits, QoS

## Objective

Configure liveness/readiness/startup probes and CPU/memory requests/limits;
explain OOMKilled, throttling, scheduling and eviction.

## Lecture

Probes (kubelet asks container "are you ok?"):

- **Readiness**: fail → removed from Service endpoints (no traffic), not killed.
  Use for "temporarily can't serve" (DB down, warming up).
- **Liveness**: fail → container restarted. Use only for deadlock/hang;
  too-aggressive liveness causes restart loops.
- **Startup**: protects slow starters; liveness waits until startup passes.
Types: httpGet, tcpSocket, exec, gRPC. Tune initialDelay/period/failureThreshold.

Resources: **requests** = guaranteed minimum, used by scheduler to place pod;
**limits** = ceiling. CPU limit → throttling (slow, not killed). Memory limit
exceeded → **OOMKilled** (exit 137). No requests = BestEffort QoS, evicted
first under node pressure; requests=limits = Guaranteed. Always set requests;
set memory limit; CPU limit is debated (many teams omit it to avoid throttling).

## Demo

```bash
kubectl apply -f modules/kubernetes-mastery/manifests/12-probes-resources.yaml
kubectl get pods -l app=km-probe
kubectl describe pod -l app=km-probe | grep -A3 -i probe
kubectl top pods 2>/dev/null || echo "metrics-server not installed yet (lesson 13)"
```

## Break it / fix it

Point readiness at `/wrong-path` → pod Running but 0/1 Ready, endpoints empty,
Service dead while pod "looks up". This is the classic. Fix path → Ready.
Then set memory limit `10Mi` on nginx → OOMKilled/CrashLoop; `describe`
shows `OOMKilled`, exit 137. Raise limit.

## Interview questions

1. *Liveness vs readiness?* Restart vs remove-from-traffic.
2. *Requests vs limits?* Scheduling guarantee vs ceiling; CPU throttle vs memory kill.
3. *Exit code 137?* SIGKILL, usually OOM.

## Checklist

- [ ] Saw Running-but-not-Ready and OOMKilled, fixed both
- [ ] Every manifest I write now has requests + probes
