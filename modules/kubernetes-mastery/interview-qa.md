# Kubernetes interview Q&A bank — 120 questions, short answers

Say the short answer first, then one example from your Kind labs / TCS pipeline.

## Basics & Docker (1–20)

1. **What is Kubernetes?** Orchestrator keeping declared desired state true across machines.
2. **Desired vs actual state?** YAML declaration vs live reality; controllers reconcile.
3. **Image vs container?** Immutable layered package vs running instance.
4. **Why containers vs VMs?** Share host kernel, start in ms, smaller; weaker isolation than VM.
5. **Dockerfile layer cache?** Unchanged layers reused; order stable instructions first.
6. **Multi-stage build?** Build in stage 1, copy artifact to slim runtime stage.
7. **Registry?** Image store (ECR/Docker Hub); push/pull by name:tag/digest.
8. **latest tag risk?** Mutable, unrepeatable deploys; pin version/digest.
9. **How containers talk (Docker)?** Same user-defined network, DNS name + container port.
10. **EXPOSE vs -p?** Document vs publish host port.
11. **Volume vs bind mount?** Docker-managed storage vs host folder mapping.
12. **Container data survives?** Only volumes/external storage, not writable layer.
13. **PID 1 in container?** Main process; exits = container stops; handle SIGTERM.
14. **Bind 0.0.0.0 why?** Accept forwarded traffic, not only loopback.
15. **Connection refused vs timeout?** Port closed vs no reply (firewall/routing).
16. **502 meaning?** Proxy up, backend unreachable.
17. **DNS in Docker/K8s?** Embedded/CoreDNS resolves service names to IPs.
18. **TCP vs UDP?** Reliable ordered vs fast best-effort.
19. **Port vs IP?** IP = machine, port = process door on it.
20. **YAML tab error?** YAML forbids tabs for indentation; use 2 spaces.

## Architecture & workloads (21–45)

1. **Control plane parts?** API server, etcd, scheduler, controllers, cloud CCM.
2. **Node parts?** kubelet, kube-proxy, container runtime (containerd).
3. **etcd role?** Cluster state database; backup = state backup.
4. **kubectl apply flow?** API→etcd→controllers→RS→pods→scheduler→kubelet→ready→endpoints.
5. **Scheduler does?** Chooses node by resources/affinity/taints.
6. **kubelet does?** Runs pods on its node, probes, reports status.
7. **Pod?** Co-scheduled containers sharing network/storage, one IP.
8. **Sidecar vs init?** Alongside vs run-before-must-succeed.
9. **Labels/selectors?** Tags + queries; Services/Deployments find pods this way.
10. **ReplicaSet?** Maintains N identical pods.
11. **Deployment adds?** Rolling update, rollback, revision history over ReplicaSets.
12. **Rolling update safety?** maxSurge/maxUnavailable + readiness gates.
13. **Rollback command?** kubectl rollout undo deployment/x.
14. **StatefulSet when?** Stable identity + per-pod storage (databases).
15. **DaemonSet when?** One pod per node (agents).
16. **Job vs CronJob?** Run-to-completion vs scheduled.
17. **Pod phases?** Pending, Running, Succeeded, Failed, Unknown.
18. **CrashLoopBackOff?** Container exits repeatedly; check logs --previous.
19. **ImagePullBackOff?** Image/tag/registry/auth problem; describe Events.
20. **Pending pod?** Unschedulable: resources/taints/PVC; describe Events.
21. **OOMKilled 137?** Memory limit exceeded; raise limit/fix leak.
22. **Taints/tolerations?** Node repels pods unless pod tolerates (dedicated nodes).
23. **Affinity/anti-affinity?** Prefer/require co-location or spreading.
24. **Namespace?** Scoping for names, quotas, RBAC, policies.
25. **Cattle not pets?** Pods replaceable; never depend on pod IP/name.

## Networking & storage (46–70)

1. **Service?** Stable IP/DNS + load balancing over ready pods by selector.
2. **ClusterIP/NodePort/LoadBalancer?** Internal / node port / cloud LB.
3. **Headless service?** No ClusterIP; DNS returns pod IPs (StatefulSet).
4. **Endpoints empty why?** Selector mismatch or no ready pods.
5. **kube-proxy role?** Node rules routing Service IP to pod IP.
6. **Service DNS name?** svc.namespace.svc.cluster.local; short name same ns.
7. **Ingress vs Service?** L7 HTTP host/path routing vs L4 stable IP.
8. **Ingress controller?** Proxy (nginx/ALB) implementing Ingress rules.
9. **TLS termination?** At ingress/LB, cert from Secret/cert-manager.
10. **NetworkPolicy default?** Allow-all until selected, then deny except allowed.
11. **CNI?** Container Network Interface plugin giving pods IPs (VPC CNI, Calico, Cilium).
12. **PV vs PVC vs StorageClass?** Supply vs request vs provisioning template.
13. **RWO vs RWX?** One node read-write vs many nodes (EBS vs EFS).
14. **Reclaim Delete vs Retain?** Disk removed with PVC vs kept.
15. **emptyDir?** Pod-lifetime scratch volume.
16. **ConfigMap vs Secret?** Plain config vs sensitive (base64, protect access).
17. **Secret base64 secure?** No, encoding only; encrypt etcd, external manager.
18. **Env vs mounted config update?** Env fixed at start; files can update; restart to apply.
19. **CreateContainerConfigError?** Missing ConfigMap/Secret/key.
20. **Readiness vs liveness?** Remove from traffic vs restart container.
21. **Startup probe?** Protects slow starters from liveness kills.
22. **Requests vs limits?** Scheduling guarantee vs ceiling.
23. **CPU limit effect?** Throttling. **Memory limit?** OOMKill.
24. **QoS classes?** Guaranteed, Burstable, BestEffort (eviction order).
25. **HPA?** Scales replicas on metrics; needs metrics + requests.

## Operations, Helm, GitOps, security (71–95)

1. **HPA vs Cluster Autoscaler vs VPA?** Pods vs nodes vs pod size.
2. **Helm chart/release/values?** Package / installed instance / config.
3. **helm template why?** Render locally, review diff before deploy.
4. **Helm vs Kustomize?** Templating+packaging vs overlay patches.
5. **GitOps?** Git source of truth, in-cluster agent reconciles (Argo CD/Flux).
6. **Push vs pull CD?** CI pushes with creds vs agent pulls from Git.
7. **Drift?** Live ≠ Git; detect/self-heal.
8. **RBAC Role vs ClusterRole?** Namespaced vs cluster-wide permissions.
9. **ServiceAccount?** Pod identity for API/AWS (IRSA) access.
10. **Least privilege example?** get/list pods only; auth can-i to verify.
11. **Pod security basics?** Non-root, drop caps, no privilege escalation, RO rootfs.
12. **Pod Security Standards?** privileged/baseline/restricted namespace enforcement.
13. **Image security?** Minimal base, scan, pin digest, non-root.
14. **Secret leaked in Git?** Rotate/revoke first, then purge.
15. **Prometheus model?** Pull-scrapes /metrics, PromQL, Alertmanager.
16. **Grafana role?** Dashboards over Prometheus/Loki/Tempo.
17. **Golden signals?** Latency, traffic, errors, saturation.
18. **Logs command?** kubectl logs -f, --previous, -l app=x.
19. **Debug order?** get → describe Events → logs --previous → endpoints/DNS.
20. **Rollout stuck?** New pods not Ready: probe/image; undo to recover.
21. **Node NotReady?** kubelet/network/disk pressure; pods rescheduled after timeout.
22. **Drain node?** kubectl drain: evict pods safely for maintenance.
23. **ResourceQuota?** Namespace caps on CPU/memory/objects.
24. **LimitRange?** Default/min/max requests-limits per namespace.
25. **Admission controllers?** Validate/mutate on API write (policy, injection).

## EKS, Dataproc, scenario (96–120)

1. **EKS manages what?** Control plane HA/patching; you manage nodes/workloads.
2. **IRSA?** ServiceAccount → IAM role via OIDC; no node-wide AWS creds.
3. **ALB ingress on EKS?** AWS Load Balancer Controller creates ALB from Ingress.
4. **EBS vs EFS CSI?** RWO block vs RWX shared filesystem.
5. **VPC CNI issue?** Pods consume VPC IPs; subnet IP exhaustion possible.
6. **Fargate vs node group?** Serverless pods vs EC2 nodes you size/patch.
7. **Karpenter?** Just-in-time node provisioning/autoscaling.
8. **EKS upgrade order?** Control plane → addons → nodes, test in staging.
9. **Private EKS endpoint?** API only inside VPC; CI needs network path.
10. **Dataproc?** GCP managed Spark/Hadoop; serverless + on-GKE options.
11. **Databricks vs Dataproc?** Lakehouse platform vs GCP Spark service.
12. **Spark driver/executor?** Coordinates vs computes partitions.
13. **Spark on K8s RBAC why?** Driver creates executor pods via API.
14. **Your K8s experience?** Honest story, lesson 20 — pipelines to EKS + Kind hands-on.
15. **Deploy new version safely?** Rolling update, readiness, maxUnavailable 0, monitor, undo ready.
16. **App down, pods Running?** Check Ready/endpoints/probe, Service selector, Ingress backend.
17. **DB pod deleted, data?** PVC survives; StatefulSet identity returns.
18. **Traffic spike plan?** HPA + requests right-sized + cluster autoscaling + load test.
19. **Config change rollout?** Update ConfigMap + rollout restart / checksum annotation.
20. **Secret rotation?** External manager sync + pod restart; revoke old.
21. **Multi-env strategy?** Namespaces/clusters + Helm values per env + GitOps branches/folders.
22. **Cost control K8s?** Right-size requests, autoscale, spot nodes, delete idle, namespace quotas.
23. **Backup strategy?** etcd snapshots (self-managed), Velero for resources+volumes, DB-native backups.
24. **Blue/green vs canary?** Two versions switch traffic vs gradual % shift with metrics.
25. **Why Kubernetes for microservices?** Scheduling, self-healing, discovery, scaling, declarative deploys at scale.
