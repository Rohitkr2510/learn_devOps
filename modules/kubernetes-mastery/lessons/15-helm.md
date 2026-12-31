# 15 · Helm — package manager for Kubernetes

## Objective

Install, upgrade, rollback a release; read/write a chart (Chart.yaml, values,
templates); template/lint locally without a cluster.

## Lecture

Copy-pasting YAML per environment breaks. **Helm chart** = templated manifests

+ `values.yaml` defaults; **release** = one installed instance with its values
and revision history. `helm template` renders locally (debug/CI),
`helm lint` checks, `helm upgrade --install` is idempotent deploy,
`helm rollback` returns to a revision, `helm history` audits.
Templating: `{{ .Values.replicas }}`, `{{ include "chart.fullname" . }}`,
conditionals/loops, checksum annotation to restart pods on config change.
Alternatives: Kustomize (overlay patches, no templating) — know both names;
many teams use Helm for third-party, Kustomize for own apps, or both via Argo CD.

## Demo

```bash
cd modules/kubernetes-mastery/capstone
helm lint .
helm template km . --set replicaCount=3 | head -60
helm upgrade --install km . -n km --create-namespace
helm -n km history km
helm -n km upgrade km . --set replicaCount=2
helm -n km rollback km 1
kubectl -n km get deploy,pods,svc
```

## Break it / fix it

Typo a values key (`replicaCount`→`replicaCounts`) → template renders default
silently. Lesson: `helm template` + diff before upgrade; strict values schema
(`values.schema.json`) catches typos in real charts.

## Interview questions

1. *Chart vs release vs values?* Package vs installed instance vs config.
2. *Helm vs Kustomize?* Templating+packaging vs overlay patching.
3. *How do you debug a chart?* lint, template, dry-run, diff.

## Checklist

+ [ ] Rendered, installed, upgraded, rolled back a release
