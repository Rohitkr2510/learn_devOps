# Kubernetes Mastery — zero to interview-ready, $0 local

A complete track for a learner who knows **nothing** about Docker or Kubernetes
yet, and for a working DevOps engineer whose pipelines deploy *to* Kubernetes
but who has never operated a cluster. Everything runs locally with Docker +
Kind (Kubernetes in Docker). No cloud account, no credit card, no money.

> Honesty note for interviews: finishing this track gives you **hands-on local
> Kubernetes** (Kind). It does not make you a production cluster operator.
> Lesson 20 shows how to say exactly that, confidently, and map it to EKS
> (Amazon Elastic Kubernetes Service).

## How to use this track

1. Do lessons **in order**. Each lesson: plain-English lecture → diagram →
   demo you run → expected output → break-it/fix-it drill → interview Q&A.
2. Type commands yourself; do not only read. Commit your notes daily —
   that is also how your GitHub graph stays green honestly.
3. One lesson a day ≈ 23 days. Two a day ≈ 12 days. Do not skip Docker
   networking (lesson 03); most Kubernetes confusion is networking confusion.
4. Keep a `my-notes.md` (your own file, not in this repo) with one line per
   lesson: "today I can explain ___".

## Map

| # | Lesson | You will be able to explain |
| --- | -------- | ------------------------------ |
| 00 | [Roadmap & setup check](lessons/00-roadmap.md) | what you need, $0 tools |
| 01 | [Linux & networking prerequisites](lessons/01-linux-networking.md) | process, port, IP, DNS, curl |
| 02 | [Docker from zero](lessons/02-docker-basics.md) | image vs container, Dockerfile, layers |
| 03 | [Docker networking: how containers talk](lessons/03-docker-networking.md) | bridge, DNS by name, port publish, Compose |
| 04 | [YAML, kubectl & Kind setup](lessons/04-yaml-kubectl-kind.md) | manifest anatomy, local cluster |
| 05 | [Kubernetes architecture](lessons/05-architecture.md) | control plane, node, etcd, reconciliation |
| 06 | [Pod](lessons/06-pod.md) | smallest unit, sidecar, lifecycle |
| 07 | [ReplicaSet, Deployment, rollout](lessons/07-deployment.md) | desired state, rolling update, rollback |
| 08 | [Service & cluster DNS](lessons/08-service-dns.md) | ClusterIP/NodePort/LoadBalancer, endpoints |
| 09 | [Ingress](lessons/09-ingress.md) | HTTP routing, ingress controller |
| 10 | [ConfigMap & Secret](lessons/10-config-secret.md) | config outside image, env vs volume |
| 11 | [Storage: PV, PVC, StorageClass](lessons/11-storage.md) | why pods need claims, dynamic provisioning |
| 12 | [Probes, resources, QoS](lessons/12-probes-resources.md) | liveness/readiness/startup, requests/limits |
| 13 | [Scaling & HPA](lessons/13-hpa.md) | horizontal pod autoscaling, metrics-server |
| 14 | [Namespace, ServiceAccount, RBAC](lessons/14-rbac.md) | who may do what, least privilege |
| 15 | [Helm](lessons/15-helm.md) | chart, values, template, release, rollback |
| 16 | [GitOps with Argo CD](lessons/16-gitops-argocd.md) | Git as source of truth, sync, drift |
| 17 | [Observability basics](lessons/17-observability.md) | metrics/logs, Prometheus, Grafana, alerts |
| 18 | [Security basics](lessons/18-security.md) | Pod Security, NetworkPolicy, image scanning |
| 19 | [Troubleshooting playbook](lessons/19-troubleshooting.md) | CrashLoop, ImagePullBackOff, Pending, OOMKilled, DNS |
| 20 | [EKS & interview mapping](lessons/20-eks-interview.md) | managed control plane, IRSA, honest story |
| 21 | [Dataproc & Spark on Kubernetes (optional)](lessons/21-dataproc-spark.md) | Spark operator, Dataproc vs GKE/EKS |
| 22 | [Capstone](lessons/22-capstone.md) | FastAPI + Postgres + Nginx, Helm, Kind |

Plus: [Interview Q&A bank (120 questions)](interview-qa.md) ·
[kubectl cheat sheet](cheat-sheet.md) · [Troubleshooting](troubleshooting.md)

## Relationship to M21–M23

M21–M23 are short guided labs inside the dashboard. This track is the deep
lecture + demo companion: same app, far more explanation, interview depth.
Do M21 after lesson 07, M22 after lesson 11, M23 after lesson 16.

## Verify / clean up

```bash
bash modules/kubernetes-mastery/verify.sh   # static checks, no cluster needed
bash modules/kubernetes-mastery/cleanup.sh  # deletes the Kind cluster + namespace
```
