# 17 · Observability — metrics, logs, Prometheus & Grafana basics

## Objective

Explain the three pillars, scrape metrics, read a Grafana dashboard, and
write one useful alert. Closes the Prometheus/Grafana honesty gap — locally.

## Lecture

**Metrics** (numbers over time: CPU, request rate, error rate, latency),
**logs** (events text), **traces** (one request across services).
**Prometheus** scrapes `/metrics` endpoints on an interval, stores time
series, queries with PromQL (`rate(http_requests_total[5m])`), alerts via
Alertmanager. **Grafana** visualises Prometheus (and Loki for logs, Tempo
for traces). Kubernetes basics: kube-state-metrics (object state),
node-exporter (node), cAdvisor via kubelet (container usage), ServiceMonitor
CRDs from Prometheus Operator (kube-prometheus-stack Helm chart installs all).
Golden signals: latency, traffic, errors, saturation. Alert on symptoms
(users hurt: error rate, p95 latency), not every cause.

## Demo (lightweight on Kind)

```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm upgrade --install monitoring prometheus-community/kube-prometheus-stack \
  -n monitoring --create-namespace \
  --set grafana.adminPassword=admin --set prometheus.prometheusSpec.retention=6h
kubectl -n monitoring get pods
kubectl -n monitoring port-forward svc/monitoring-grafana 3000:80
# open http://127.0.0.1:3000  admin/admin  -> Dashboards: Kubernetes / Compute Resources / Pod
kubectl -n monitoring port-forward svc/monitoring-kube-prometheus-prometheus 9090:9090
# PromQL: sum(rate(container_cpu_usage_seconds_total[5m])) by (pod)
```

Heavy on small laptops: if pods OOM, set retention short / disable alertmanager
in values; note it in troubleshooting — that is real capacity learning.

## Break it / fix it

Kill a pod repeatedly (bad image) → Grafana restart count climbs; write alert
rule idea: `increase(kube_pod_container_status_restarts_total[10m]) > 3`.
Logs meanwhile: `kubectl logs -f`, `--previous`, `-l app=x --prefix`.

## Interview questions

1. *Prometheus pull vs push?* Scrapes targets; Pushgateway for batch jobs.
2. *Metrics vs logs vs traces?* When each answers the question.
3. *What would you alert on first?* Error rate + latency (golden signals), pod restarts.

## Checklist

- [ ] Saw my pods in Grafana; ran one PromQL query; can name golden signals
