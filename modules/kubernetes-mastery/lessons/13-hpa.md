# 13 · Scaling & Horizontal Pod Autoscaler (HPA)

## Objective

Autoscale pods on CPU, explain metrics pipeline, and distinguish HPA from
cluster autoscaling and VPA.

## Lecture

**HPA** watches metrics (CPU/memory/custom) and adjusts Deployment replicas
between min/max to hold a target (e.g. 50% CPU *of requests* — requests must
be set, lesson 12). Needs **metrics-server** for resource metrics.
Scale-up fast, scale-down slow (stabilisation window) to avoid flapping.
**Cluster Autoscaler/Karpenter** adds *nodes* when pods can't schedule;
HPA adds *pods*. **VPA** adjusts requests/limits (vertical). Load test
honestly: CPU burn endpoint or `hey`/`ab` against port-forward.

## Demo

```bash
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
kubectl -n kube-system patch deployment metrics-server --type=json \
  -p '[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'  # Kind only
kubectl apply -f modules/kubernetes-mastery/manifests/13-hpa.yaml
kubectl get hpa -w   # TARGETS cpu %/50%, REPLICAS grows under load
# in another terminal: load generator pod
kubectl run load --rm -it --image=busybox:1.36 --restart=Never -- \
  sh -c 'while true; do wget -qO- http://km-web >/dev/null; done'
kubectl top pods
```

## Break it / fix it

HPA shows `<unknown>/50%` → metrics-server missing/not ready or no CPU
requests. Debug: `kubectl top pods` first; if that fails, HPA cannot work.

## Interview questions

1. *HPA vs Cluster Autoscaler vs VPA?* Pods vs nodes vs pod size.
2. *Why requests required for CPU HPA?* Utilisation is % of request.
3. *Scale on queue length?* Custom/external metrics (Prometheus Adapter/KEDA).

## Checklist

- [ ] Watched replicas scale up under load and back down
