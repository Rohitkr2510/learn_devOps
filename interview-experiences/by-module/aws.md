# Aws Interview Questions

Questions: 10 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. EC2 running but app not accessible via ALB?

- **Company:** TechMahindra · **Round:** Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Target health, SG, listener/rule, app port/path, subnet/route, logs.
- **Deep dive / follow-up:** Health check mismatch, NACL, TLS.
- **Rohit honest angle:** AWS SAA + deployment.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 2. Design HA scalable 3-tier AWS?

- **Company:** TechMahindra · **Round:** Design · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Route53, ALB multi-AZ, ASG/ECS private, RDS Multi-AZ, cache, WAF, backups.
- **Deep dive / follow-up:** RTO/RPO, cost, AZ failure.
- **Rohit honest angle:** Architecture design honest, implementation separate.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 3. VPC public private subnet, NAT, IGW?

- **Company:** Accenture · **Round:** Technical · **Module:** aws · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Public route IGW, private NAT egress, SG stateful, NACL stateless.
- **Deep dive / follow-up:** Endpoints S3/Dynamo, flow logs.
- **Rohit honest angle:** SAA strength.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 4. IAM role vs user vs policy, least privilege?

- **Company:** Amazon · **Round:** Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Roles temporary credentials for services, policies permissions, no keys in code.
- **Deep dive / follow-up:** IRSA/OIDC for EKS, permission boundary.
- **Rohit honest angle:** ECR permission incident RCA.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 5. S3 storage classes, versioning, lifecycle?

- **Company:** Amazon · **Round:** Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Standard to Glacier by access, versioning delete marker, lifecycle transition/expire, encryption.
- **Deep dive / follow-up:** Presigned URL, bucket policy public block.
- **Rohit honest angle:** Terraform state bucket.
- **Source:** <https://www.glassdoor.com/Interview/Amazon-Devops-Engineer-Interview-Questions-EI_IE6036.0,6_KO7,22.htm>

## 6. ECS vs EKS vs EC2 vs Lambda choose?

- **Company:** Amazon · **Round:** Design · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Lambda event short, ECS containers simpler, EKS K8s ecosystem, EC2 control.
- **Deep dive / follow-up:** Ops overhead, scaling, cost.
- **Rohit honest angle:** Pipelines deploy EKS, not cluster ops.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 7. RDS Multi-AZ vs read replica?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Multi-AZ synchronous standby failover HA, replica async read scaling/reporting.
- **Deep dive / follow-up:** Backup PITR, failover DNS.
- **Rohit honest angle:** Architecture cost model.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 8. Route53 routing policies health checks?

- **Company:** Amazon · **Round:** Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Simple weighted latency failover geolocation, health check removes unhealthy.
- **Deep dive / follow-up:** TTL tradeoff DNS cache.
- **Rohit honest angle:** DR both regions story.
- **Source:** <https://portlumeai.com/companies/amazon-devops-engineer>

## 9. CloudWatch metrics logs alarms?

- **Company:** Amazon · **Round:** Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Metrics, log groups/insights, alarms SNS, dashboards, Container Insights.
- **Deep dive / follow-up:** Golden signals, alarm fatigue.
- **Rohit honest angle:** Observability gap learning.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 10. Reduce AWS cost without hurting reliability?

- **Company:** Amazon · **Round:** Behavioral/Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Right-size, schedules non-prod, lifecycle, Savings Plans, delete orphan, cache/CDN.
- **Deep dive / follow-up:** Measure before/after, Frugality STAR.
- **Rohit honest angle:** Cost estimation model experience.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 11. App on EC2 in account B must read S3 in account A — how?

- **Company:** Walmart · **Round:** Technical round 1 (candidate post) · **Module:** aws · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Both sides must allow it. The EC2 instance gets an IAM role with s3:GetObject on that bucket/prefix, and the bucket policy in account A allows that role principal. If objects are KMS-encrypted, the key policy must also allow the role. No access keys on the instance, scope to prefix, and test with a denied action to prove least privilege.
- **Deep dive / follow-up:** Bucket owner enforced/ACLs off, VPC endpoint policies, presigned URLs for temporary external access.
- **Rohit honest angle:** IAM roles and ECR permission RCA are real experience.
- **Source:** <https://www.linkedin.com/posts/praveen-singampalli_my-walmart-interview-experience-for-senior-activity-7370647281919987712-xYgl>

## 12. Private-subnet EC2 needs packages, no NAT and no bastion — options?

- **Company:** Walmart · **Round:** Technical round 2 (candidate post) · **Module:** aws · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Keep it private and bring the service to it: VPC interface/gateway endpoints for S3 and other AWS services, a private artefact repository or golden AMI with packages baked in, or Systems Manager for patching and access without inbound ports. If general internet is truly needed, that is what NAT or a proxy is for — I would not open the instance publicly just to patch it.
- **Deep dive / follow-up:** Endpoint policies, PrivateLink, AMI pipeline with Jenkins.
- **Rohit honest angle:** AMI/pipeline thinking fits his Jenkins strength; SSM depth is learning.
- **Source:** <https://www.linkedin.com/posts/praveen-singampalli_my-walmart-interview-experience-for-senior-activity-7370647281919987712-xYgl>

## 13. How do you design a service to survive losing one Availability Zone?

- **Company:** Netflix · **Round:** Reliability (reported pattern) · **Module:** aws · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Replicas must already run in more than one zone, with the load balancer sending traffic only to healthy targets and enough spare capacity in the surviving zones to absorb the shift. Data is the harder half: the database needs a Multi-AZ or replicated setup with a tested failover, and anything stored on a single instance disk is treated as disposable. Then I test it by draining a zone in a controlled exercise, because untested failover usually fails on capacity, DNS caching or a forgotten single-zone dependency.
- **Deep dive / follow-up:** Topology spread and anti-affinity, PodDisruptionBudgets, stateful workloads, and cost of idle headroom.
- **Rohit honest angle:** AWS deployment and DR work are real; his pipelines deploy to EKS while cluster operations sit with a separate team, so keep Kubernetes mechanics as learning.
- **Source:** <https://medium.com/@arvindverma021/netflix-sre-interview-questions-and-answers-18-production-scenarios-every-reliability-engineer-62c354db3819>
