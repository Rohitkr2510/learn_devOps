# 10 · ConfigMap & Secret — config outside the image

## Objective

Inject config as env vars and files; handle secrets honestly; trigger rollout on change.

## Lecture

Same image, many environments: config must not be baked in.
**ConfigMap** = non-sensitive key-values/files. **Secret** = sensitive values,
base64-encoded in YAML (encoding ≠ encryption!), stored in etcd; production:
encrypt etcd at rest, restrict RBAC, prefer external managers (AWS Secrets
Manager + External Secrets Operator / CSI driver) and never commit real
secrets to Git. Consume via `envFrom`, single `env.valueFrom`, or volume
mount (files update in place; env vars do **not** — restart pods to pick up).
Change config → `kubectl rollout restart deployment/x` or checksum annotation
(Helm lesson) so pods actually reload.

## Demo

```bash
kubectl apply -f modules/kubernetes-mastery/manifests/10-config-secret.yaml
kubectl logs deploy/km-config | head
kubectl exec deploy/km-config -- sh -c 'echo $APP_MODE; cat /etc/km/app.conf'
kubectl create secret generic demo --from-literal=password='change-me' --dry-run=client -o yaml
```

## Break it / fix it

Reference a missing ConfigMap key → pod `CreateContainerConfigError`.
`describe pod` names the missing key. Fix key name; pod recovers alone.
Also decode a Secret: `kubectl get secret km-secret -o jsonpath='{.data.password}' | base64 -d`
— prove to yourself base64 is not protection.

## Interview questions

1. *ConfigMap vs Secret?* Sensitivity + handling; both key-value, Secret
   base64 + tighter access, ideally external manager.
2. *Env vs volume mount?* Env fixed at start; mounted files can update.
3. *How do pods pick up config change?* Restart/rollout; checksum annotation.

## Checklist

- [ ] Config via env + file; decoded a secret; saw CreateContainerConfigError
