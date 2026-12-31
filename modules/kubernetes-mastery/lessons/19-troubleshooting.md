# 19 · Troubleshooting playbook

## Objective

Debug any broken pod/service with a fixed order, under interview pressure.

## The order (memorise)

```bash
kubectl get pods -n <ns> -o wide          # STATUS tells the class
kubectl describe pod <pod> -n <ns>        # Events at bottom = gold
kubectl logs <pod> -n <ns> --previous     # app's own words
kubectl get events -n <ns> --sort-by=.lastTimestamp
kubectl get svc,endpoints -n <ns>         # traffic path
kubectl exec -it <pod> -- sh              # DNS, curl, env, files
```

| Symptom | Usual causes | First check |
| --- | --- | --- |
| Pending | no node fits: requests too big, taints, PVC unbound | describe pod Events |
| ImagePullBackOff | bad tag, private registry/no pull secret, rate limit | describe Events, image name |
| CrashLoopBackOff | app exits: bad config, missing env/secret, port clash | logs --previous |
| OOMKilled (137) | memory limit too low / leak | describe, top, raise limit |
| Running 0/1 Ready | readiness probe path/port wrong | describe probe, endpoints |
| CreateContainerConfigError | missing ConfigMap/Secret/key | describe names it |
| Service unreachable | selector mismatch, no endpoints, wrong port | get endpoints, labels |
| DNS fails in pod | wrong svc name/namespace, CoreDNS down | nslookup, kube-system pods |
| Ingress 502/503 | backend svc/endpoints dead, controller logs | endpoints + controller logs |
| Rollout stuck | new pods never Ready (probe/image) | rollout status, describe new pod |
| HPA unknown | metrics-server down, no requests | kubectl top |
| PVC Pending | no StorageClass/capacity | describe pvc |

## Demo: break five things on purpose

```bash
kubectl apply -f modules/kubernetes-mastery/manifests/19-broken.yaml
kubectl get pods -l lab=broken
# diagnose each with the order above, fix in the file, re-apply, all Running/Ready
```

## Interview answer shape

"First `get pods` to classify, `describe` for Events, `logs --previous` for
app error, then endpoints/DNS for traffic. I fix the cause, not restart
blindly — restarts hide evidence." Say this calmly; it is what seniors do.

## Checklist

- [ ] Diagnosed all five broken pods without looking at answers first
