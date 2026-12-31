# Troubleshooting — Kubernetes Mastery

Start with lesson 19 order: get → describe Events → logs --previous → endpoints/DNS.

| Problem | Fix |
| --- | --- |
| docker: cannot connect to daemon | Start Docker Desktop / systemctl start docker |
| kind create: port 80 in use | Stop local web server or change hostPort in kind-config |
| ImagePullBackOff for km-api | Build image then `kind load docker-image km-api:1.0 --name km`; pullPolicy IfNotPresent |
| Ingress 404/502 | Controller ready? Host header km.local? Backend endpoints non-empty? |
| HPA unknown | Install metrics-server (+ --kubelet-insecure-tls on Kind), set CPU requests |
| Prometheus stack OOM on laptop | Short retention, disable alertmanager, raise Docker memory to 6-8GB |
| NetworkPolicy not blocking on Kind | kindnet does not enforce; use Calico/Cilium cluster to test enforcement |
| PVC Pending | Default StorageClass exists? `kubectl get sc`; capacity/class name correct? |
| Argo app OutOfSync after manual scale | Expected drift; change Git or disable self-heal for the experiment |
| SparkApplication: no matches for kind | Install Spark Operator CRD first; manifest alone is not enough |
| Windows line endings break scripts | Run in WSL2 Ubuntu; `git config core.autocrlf input` |
