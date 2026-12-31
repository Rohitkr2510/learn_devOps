# Kubernetes Interview Questions

Questions: 12 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Pod CrashLoopBackOff, logs show no error?

- **Company:** TechMahindra · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** describe events, previous logs, probes, OOM, config/secret, command, resources, node pressure.
- **Deep dive / follow-up:** kubectl logs --previous, get events, exit codes.
- **Rohit honest angle:** Learning Kind hands-on, not prod cluster ops yet.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 2. Deployment vs ReplicaSet vs StatefulSet vs DaemonSet?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** Deployment manages ReplicaSet rolling; StatefulSet stable identity/storage; DaemonSet per node.
- **Deep dive / follow-up:** Headless service, PVC template.
- **Rohit honest angle:** Explain from mastery module.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 3. Service types ClusterIP NodePort LoadBalancer Ingress?

- **Company:** Capgemini · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** ClusterIP internal, NodePort node port, LB cloud, Ingress L7 routing to Service.
- **Deep dive / follow-up:** EndpointSlice, selector mismatch.
- **Rohit honest angle:** EKS deploy via pipeline honest.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>

## 4. Pods Running Ready but Ingress not accessible?

- **Company:** TechMahindra · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** DNS, LB, ingress class/rules, service selector/endpoints, readiness, NetworkPolicy, TLS.
- **Deep dive / follow-up:** curl in cluster vs outside, describe ingress.
- **Rohit honest angle:** Troubleshoot layer cake.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 5. HPA configured but not scaling?

- **Company:** TechMahindra · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** Metrics server, requests set, target, max replicas, resource quotas, app bottleneck not CPU.
- **Deep dive / follow-up:** Custom metrics, VPA conflict, cluster autoscaler nodes.
- **Rohit honest angle:** Gap practise Kind metrics.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 6. Rolling deployment 503 intermittent, zero downtime?

- **Company:** TechMahindra · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** Readiness probe, maxUnavailable 0, surge, preStop/drain, connection handling.
- **Deep dive / follow-up:** PDB, grace period, LB deregistration.
- **Rohit honest angle:** Release experience angle.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 7. Liveness vs readiness vs startup probe?

- **Company:** Google SRE · **Round:** Technical · **Module:** kubernetes · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Liveness restart, readiness traffic, startup slow boot protection.
- **Deep dive / follow-up:** Wrong probe causes CrashLoop.
- **Rohit honest angle:** JPM health check scenario.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>

## 8. Pod Pending reasons?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** Insufficient CPU/mem, taints, affinity, PVC unbound, image pull secret, quota.
- **Deep dive / follow-up:** describe events scheduler.
- **Rohit honest angle:** Practise broken pods.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 9. ConfigMap vs Secret, secret safety?

- **Company:** Amazon · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** Config non-sensitive, Secret base64 not encryption; use KMS/External Secrets, RBAC, rotation.
- **Deep dive / follow-up:** etcd encryption, mount vs env.
- **Rohit honest angle:** AWS Secrets Manager angle.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 10. PV PVC StorageClass?

- **Company:** Capgemini · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** PVC request, PV provisioned, StorageClass dynamic provisioner, access modes reclaim.
- **Deep dive / follow-up:** Stateful, backup snapshot.
- **Rohit honest angle:** EBS CSI on EKS theory.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>

## 11. Taints tolerations affinity nodeSelector?

- **Company:** Amazon · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** Taint repel, toleration allow, affinity attract rules required/preferred.
- **Deep dive / follow-up:** Scheduling stateful/GPU, topology spread.
- **Rohit honest angle:** Interview theory, Kind demo.
- **Source:** <https://www.glassdoor.com/Interview/Amazon-Devops-Engineer-Interview-Questions-EI_IE6036.0,6_KO7,22.htm>

## 12. Explain kubectl apply sequence?

- **Company:** Accenture · **Round:** Technical · **Module:** kubernetes · **Verified source:** no — unverified/aggregated
- **60–90s answer:** API server auth, etcd, controller reconcile, scheduler, kubelet, CNI, probes, endpoints.
- **Deep dive / follow-up:** Declarative desired state.
- **Rohit honest angle:** Flag source aggregated unverified.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>
