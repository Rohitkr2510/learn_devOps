# TechMahindra DevOps Interview Experience

Questions: 14 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Image vs container, layers?

- **Company:** TechMahindra · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Image immutable template layers, container running instance writable layer.
- **Deep dive / follow-up:** Cache, copy-on-write, registry digest.
- **Rohit honest angle:** Daily Docker builds in Jenkins.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 2. How to reduce image size?

- **Company:** TechMahindra · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Multi-stage, alpine/distroless, fewer layers, clean cache same layer.
- **Deep dive / follow-up:** Measure, security tradeoffs musl.
- **Rohit honest angle:** Deployment speed 10 min story.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 3. Pod CrashLoopBackOff, logs show no error?

- **Company:** TechMahindra · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** describe events, previous logs, probes, OOM, config/secret, command, resources, node pressure.
- **Deep dive / follow-up:** kubectl logs --previous, get events, exit codes.
- **Rohit honest angle:** Learning Kind hands-on, not prod cluster ops yet.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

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

## 7. EC2 running but app not accessible via ALB?

- **Company:** TechMahindra · **Round:** Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Target health, SG, listener/rule, app port/path, subnet/route, logs.
- **Deep dive / follow-up:** Health check mismatch, NACL, TLS.
- **Rohit honest angle:** AWS SAA + deployment.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 8. Design HA scalable 3-tier AWS?

- **Company:** TechMahindra · **Round:** Design · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Route53, ALB multi-AZ, ASG/ECS private, RDS Multi-AZ, cache, WAF, backups.
- **Deep dive / follow-up:** RTO/RPO, cost, AZ failure.
- **Rohit honest angle:** Architecture design honest, implementation separate.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 9. Pipeline succeeds but prod not updated?

- **Company:** TechMahindra · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Wrong branch/tag/image digest, cache, deploy target, rollout not complete, CDN cache.
- **Deep dive / follow-up:** Immutable tag SHA, verify version endpoint.
- **Rohit honest angle:** Release troubleshooting.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 10. Same image Dev QA Prod without rebuild?

- **Company:** TechMahindra · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Build once promote digest, env config separate, approval gates, artifact registry.
- **Deep dive / follow-up:** Config drift, secrets per env.
- **Rohit honest angle:** Template design.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 11. Terraform state, remote backend locking?

- **Company:** TechMahindra · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** State maps resources, S3 backend version/encrypt, DynamoDB lock, least privilege.
- **Deep dive / follow-up:** State sensitive, never edit manually.
- **Rohit honest angle:** Plan dry-run experience.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 12. Plan shows prod RDS destroy recreate, do what?

- **Company:** TechMahindra · **Round:** Scenario · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** Stop, read diff, lifecycle prevent_destroy, moved/import, change causing ForceNew, backup, approval.
- **Deep dive / follow-up:** Never apply blind.
- **Rohit honest angle:** Safety mindset.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 13. Modules multi-env Dev QA Prod?

- **Company:** TechMahindra · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** Reusable module, env tfvars/backend separate state/accounts, version pin.
- **Deep dive / follow-up:** Workspace caution prod.
- **Rohit honest angle:** Template reuse parallel.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 14. Apply fails halfway recovery?

- **Company:** TechMahindra · **Round:** Scenario · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** State records created, fix error, plan again idempotent, import orphan, taint/replace carefully.
- **Deep dive / follow-up:** Lock stale force-unlock risk.
- **Rohit honest angle:** 2h to 5m automation.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>
