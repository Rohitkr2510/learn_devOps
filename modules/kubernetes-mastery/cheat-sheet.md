# kubectl cheat sheet

```bash
kubectl get pods -A -o wide            # all pods
kubectl get deploy,svc,ingress,pvc,hpa -n km
kubectl describe pod NAME -n km        # Events at bottom
kubectl logs -f deploy/km-api -n km --previous
kubectl exec -it deploy/km-api -n km -- sh
kubectl apply -f file.yaml             # declarative, re-runnable
kubectl delete -f file.yaml
kubectl rollout status/history/undo deployment/km-api -n km
kubectl scale deploy/km-api --replicas=5 -n km
kubectl set image deploy/km-api api=km-api:2.0 -n km
kubectl port-forward svc/km-nginx 8080:80 -n km
kubectl top pods -n km                 # needs metrics-server
kubectl auth can-i list pods -n km --as=system:serviceaccount:km:km-reader
kubectl explain deployment.spec.template.spec.containers
kubectl apply --dry-run=client -f file.yaml   # validate, no cluster change
kubectl get events -n km --sort-by=.lastTimestamp
kubectl config get-contexts; kubectl config use-context kind-km
helm template km capstone/ | less; helm lint capstone/
kind create cluster --name km --config manifests/kind-config.yaml
kind load docker-image km-api:1.0 --name km
kind delete cluster --name km
```

Aliases people use: `k=kubectl`, `-n` namespace, `-l app=x` label selector,
`-o yaml/jsonpath`, `--watch`. In interviews, say full commands.
