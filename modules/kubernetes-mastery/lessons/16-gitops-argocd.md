# 16 · GitOps with Argo CD

## Objective

Explain GitOps, install Argo CD on Kind, sync an app from Git, and see drift detection.

## Lecture

**GitOps**: Git is single source of truth; an agent *inside* the cluster
(Argo CD/Flux) continuously pulls desired state from Git and reconciles —
same loop as lesson 00, one level up. Benefits: audit trail (every change a
commit/PR), rollback = git revert, no kubectl-from-laptop drift, credentials
stay in cluster. Argo CD **Application** CRD points at repo/path/branch +
destination namespace; sync policy manual or automated (+prune, self-heal).
App-of-apps pattern bootstraps many apps. CI builds/pushes image + updates
image tag in Git; CD (Argo) deploys — clean CI/CD separation, and exactly how
your Jenkins pipelines would hand off in a GitOps shop.

```mermaid
flowchart LR
  Dev -->|PR merge| Git[(Git: manifests/Helm values)]
  CI[Jenkins CI] -->|push image + tag commit| Git
  Argo[Argo CD in cluster] -->|pull + reconcile| Git
  Argo --> Pods[Pods]
```

## Demo

```bash
kubectl create namespace argocd
kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
kubectl -n argocd wait --for=condition=ready pod -l app.kubernetes.io/name=argocd-server --timeout=300s
kubectl apply -f modules/kubernetes-mastery/manifests/16-argocd-app.yaml
kubectl -n argocd get applications
kubectl -n argocd port-forward svc/argocd-server 8081:443  # UI https://127.0.0.1:8081
```

Initial admin password: `kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath='{.data.password}' | base64 -d`
(local learning only; rotate/remove in real clusters).

## Break it / fix it

Manually `kubectl scale` the synced deployment → Argo shows OutOfSync; with
self-heal on, it reverts your manual change. That "fight" is GitOps working:
change Git, not the cluster.

## Interview questions

1. *Push vs pull CD?* CI pushes with cluster creds vs agent pulls from Git.
2. *Rollback in GitOps?* Revert commit; agent reconciles back.
3. *Drift?* Live state ≠ Git; detected, optionally self-healed.

## Checklist

- [ ] Argo synced an app; I caused drift and watched detection/heal
