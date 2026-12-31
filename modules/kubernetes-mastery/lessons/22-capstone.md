# 22 · Capstone — deploy a real app on Kind with Helm

## Objective

Ship FastAPI + Postgres + Nginx as one Helm release, prove self-healing,
scaling, config, storage and rollback. This is your interview demo project.

## Architecture

```mermaid
flowchart LR
  Browser -->|km.local| Ing[Ingress] --> NG[Nginx] --> API[FastAPI x2]
  API -->|postgres:5432| DB[(Postgres + PVC)]
  API -.-> CM[ConfigMap] & SEC[Secret]
```

Chart lives in `../capstone/` (values, templates for api/db/nginx/ingress/
config/secret/pvc/hpa). The API image: build from `manifests/docker-demo`
or the repo `app/` FastAPI; load into Kind without a registry:

```bash
docker build -t km-api:1.0 modules/kubernetes-mastery/manifests/docker-demo
kind load docker-image km-api:1.0 --name km
helm upgrade --install km modules/kubernetes-mastery/capstone -n km --create-namespace
kubectl -n km get pods,svc,ingress,pvc,hpa
curl -H "Host: km.local" http://127.0.0.1/
```

## Prove it (record outputs for your notes/README)

1. Delete an API pod → replacement, no downtime (2 replicas, readiness).
2. `helm upgrade` with new replicaCount → rollout; `helm rollback` → back.
3. Write data, delete DB pod → data survives (PVC).
4. Break image tag → rollout stalls, old version serves; undo.
5. `kubectl top pods`, HPA status; Grafana screenshot if lesson 17 done.

## Done when

- [ ] One `helm upgrade --install` brings the whole stack up on a fresh Kind cluster
- [ ] You can whiteboard every arrow in the diagram and name the K8s object behind it
- [ ] README in your fork shows architecture, commands, screenshots, lessons learned
- [ ] You can give the honest 60-second story from lesson 20 with this as evidence
