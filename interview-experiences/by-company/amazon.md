# Amazon DevOps Interview Experience

Questions: 22 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. What happens when you type a URL?

- **Company:** Amazon · **Round:** Technical screen · **Module:** linux · **Verified source:** yes
- **60–90s answer:** DNS, TCP, TLS, HTTP, LB/proxy, app, DB, response.
- **Deep dive / follow-up:** CDN, cache, HTTP/2, cert validation.
- **Rohit honest angle:** Explain with AWS ALB/Route53.
- **Source:** <https://portlumeai.com/companies/amazon-devops-engineer>

## 2. Write a good Dockerfile?

- **Company:** Amazon · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Multi-stage, slim base, non-root, .dockerignore, cache deps first, pin versions, healthcheck.
- **Deep dive / follow-up:** Scan image, no secrets, small attack surface.
- **Rohit honest angle:** Node20/22 incident story.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 3. VM vs container?

- **Company:** Amazon · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** VM hypervisor full OS, container shares kernel namespaces/cgroups, faster lighter.
- **Deep dive / follow-up:** Isolation/security tradeoff.
- **Rohit honest angle:** AWS ECS/EKS context.
- **Source:** <https://www.glassdoor.com/Interview/Amazon-Devops-Engineer-Interview-Questions-EI_IE6036.0,6_KO7,22.htm>

## 4. ConfigMap vs Secret, secret safety?

- **Company:** Amazon · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** Config non-sensitive, Secret base64 not encryption; use KMS/External Secrets, RBAC, rotation.
- **Deep dive / follow-up:** etcd encryption, mount vs env.
- **Rohit honest angle:** AWS Secrets Manager angle.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 5. Taints tolerations affinity nodeSelector?

- **Company:** Amazon · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** Taint repel, toleration allow, affinity attract rules required/preferred.
- **Deep dive / follow-up:** Scheduling stateful/GPU, topology spread.
- **Rohit honest angle:** Interview theory, Kind demo.
- **Source:** <https://www.glassdoor.com/Interview/Amazon-Devops-Engineer-Interview-Questions-EI_IE6036.0,6_KO7,22.htm>

## 6. IAM role vs user vs policy, least privilege?

- **Company:** Amazon · **Round:** Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Roles temporary credentials for services, policies permissions, no keys in code.
- **Deep dive / follow-up:** IRSA/OIDC for EKS, permission boundary.
- **Rohit honest angle:** ECR permission incident RCA.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 7. S3 storage classes, versioning, lifecycle?

- **Company:** Amazon · **Round:** Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Standard to Glacier by access, versioning delete marker, lifecycle transition/expire, encryption.
- **Deep dive / follow-up:** Presigned URL, bucket policy public block.
- **Rohit honest angle:** Terraform state bucket.
- **Source:** <https://www.glassdoor.com/Interview/Amazon-Devops-Engineer-Interview-Questions-EI_IE6036.0,6_KO7,22.htm>

## 8. ECS vs EKS vs EC2 vs Lambda choose?

- **Company:** Amazon · **Round:** Design · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Lambda event short, ECS containers simpler, EKS K8s ecosystem, EC2 control.
- **Deep dive / follow-up:** Ops overhead, scaling, cost.
- **Rohit honest angle:** Pipelines deploy EKS, not cluster ops.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 9. Route53 routing policies health checks?

- **Company:** Amazon · **Round:** Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Simple weighted latency failover geolocation, health check removes unhealthy.
- **Deep dive / follow-up:** TTL tradeoff DNS cache.
- **Rohit honest angle:** DR both regions story.
- **Source:** <https://portlumeai.com/companies/amazon-devops-engineer>

## 10. CloudWatch metrics logs alarms?

- **Company:** Amazon · **Round:** Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Metrics, log groups/insights, alarms SNS, dashboards, Container Insights.
- **Deep dive / follow-up:** Golden signals, alarm fatigue.
- **Rohit honest angle:** Observability gap learning.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 11. Reduce AWS cost without hurting reliability?

- **Company:** Amazon · **Round:** Behavioral/Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Right-size, schedules non-prod, lifecycle, Savings Plans, delete orphan, cache/CDN.
- **Deep dive / follow-up:** Measure before/after, Frugality STAR.
- **Rohit honest angle:** Cost estimation model experience.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 12. Explain end-to-end CI/CD pipeline you built?

- **Company:** Amazon · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Git webhook, Jenkins template, test/scan, Docker build, ECR push, deploy EKS/AWS, approval, verify, notify.
- **Deep dive / follow-up:** 60 templates, 1000+ microservices, 3-4h to 10m.
- **Rohit honest angle:** Strongest story, lead with it.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 13. Secure CI/CD secrets and supply chain?

- **Company:** Amazon · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Credential store, masked, least privilege, SAST/SCA/Checkmarx, image scan/sign, SBOM, branch protection.
- **Deep dive / follow-up:** OIDC short-lived cloud creds.
- **Rohit honest angle:** Checkmarx automation.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 14. Drift detection and correction?

- **Company:** Amazon · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** Scheduled plan, alert diff, decide code vs console change, import/update code, policy prevent console.
- **Deep dive / follow-up:** Driftctl, AWS Config.
- **Rohit honest angle:** CI plan dry-runs.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 15. Sensitive variables outputs?

- **Company:** Amazon · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** sensitive flag masks CLI not state, use Secrets Manager, restrict state access.
- **Deep dive / follow-up:** Vault, rotation.
- **Rohit honest angle:** Security angle.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 16. DNS resolution and TTL, record types?

- **Company:** Amazon · **Round:** Technical · **Module:** networking · **Verified source:** yes
- **60–90s answer:** Resolver root TLD authoritative cache TTL; A AAAA CNAME MX TXT ALIAS.
- **Deep dive / follow-up:** Split horizon, propagation myth.
- **Rohit honest angle:** Route53.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 17. PR quality gates branch protection?

- **Company:** Amazon · **Round:** Technical · **Module:** git · **Verified source:** yes
- **60–90s answer:** Reviews, CI status, CODEOWNERS, signed commits, no direct main.
- **Deep dive / follow-up:** CODEOWNERS platform team.
- **Rohit honest angle:** Shared library governance.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 18. Automate AWS cleanup boto3 safely?

- **Company:** Amazon · **Round:** Coding · **Module:** python-scripting · **Verified source:** yes
- **60–90s answer:** Dry-run list tags age, approval, delete, log, idempotent, least IAM.
- **Deep dive / follow-up:** Pagination error handling.
- **Rohit honest angle:** Python+AWS.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 19. JSON log distinct user count malformed?

- **Company:** Amazon · **Round:** Coding · **Module:** python-scripting · **Verified source:** yes
- **60–90s answer:** Stream parse try, set distinct, memory tradeoff HyperLogLog approx.
- **Deep dive / follow-up:** 10GB file.
- **Rohit honest angle:** Coding round prep.
- **Source:** <https://www.glassdoor.com/Interview/Amazon-Devops-Engineer-Interview-Questions-EI_IE6036.0,6_KO7,22.htm>

## 20. Tell me about yourself DevOps?

- **Company:** Amazon · **Round:** HR · **Module:** hr-behavioral · **Verified source:** yes
- **60–90s answer:** 2y5m full-time, TCS release/DevOps sole resource, Jenkins templates 1000+ services, AWS SAA, Celebrare CV, seeking new challenges.
- **Deep dive / follow-up:** 90 sec present past future.
- **Rohit honest angle:** Use settled facts only.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 21. Biggest production incident handled?

- **Company:** Amazon · **Round:** Behavioral · **Module:** hr-behavioral · **Verified source:** yes
- **60–90s answer:** STAR: ECR permission / Node version, impact, debug, fix, prevention checklist.
- **Deep dive / follow-up:** 50+ incident releases helped, not sole resolver.
- **Rohit honest angle:** Honest ownership.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 22. Disagree with manager/team?

- **Company:** Amazon · **Round:** Behavioral · **Module:** hr-behavioral · **Verified source:** yes
- **60–90s answer:** Data, options, listen, commit, document decision Earn Trust.
- **Deep dive / follow-up:** Release approval example.
- **Rohit honest angle:** Prepare STAR.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>
