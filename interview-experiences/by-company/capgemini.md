# Capgemini DevOps Interview Experience

Questions: 7 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Server is slow, how do you investigate?

- **Company:** Capgemini · **Round:** Technical · **Module:** linux · **Verified source:** yes
- **60–90s answer:** Check load vs CPUs, top, memory, disk IO, network, logs, recent change. Find saturated resource first.
- **Deep dive / follow-up:** uptime, top %wa, free, iostat, ss, journalctl; correlate with deploy.
- **Rohit honest angle:** Honest: Linux basics, release troubleshooting at TCS; practise iostat/vmstat.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>

## 2. How do containers talk to each other?

- **Company:** Capgemini · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Same Docker network DNS by container/service name, ports internal; published port only for host.
- **Deep dive / follow-up:** Bridge, host, none, overlay; Compose service discovery maps to K8s Service.
- **Rohit honest angle:** Key prerequisite before K8s, demo locally.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>

## 3. Service types ClusterIP NodePort LoadBalancer Ingress?

- **Company:** Capgemini · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** ClusterIP internal, NodePort node port, LB cloud, Ingress L7 routing to Service.
- **Deep dive / follow-up:** EndpointSlice, selector mismatch.
- **Rohit honest angle:** EKS deploy via pipeline honest.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>

## 4. PV PVC StorageClass?

- **Company:** Capgemini · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** PVC request, PV provisioned, StorageClass dynamic provisioner, access modes reclaim.
- **Deep dive / follow-up:** Stateful, backup snapshot.
- **Rohit honest angle:** EBS CSI on EKS theory.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>

## 5. Terraform vs CloudFormation vs Ansible?

- **Company:** Capgemini · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** TF multi-cloud declarative infra, CFN AWS native, Ansible config procedural idempotent modules.
- **Deep dive / follow-up:** Immutable infra Packer.
- **Rohit honest angle:** AWS context.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>

## 6. Logs metrics traces difference?

- **Company:** Capgemini · **Round:** Technical · **Module:** observability · **Verified source:** yes
- **60–90s answer:** Logs events, metrics aggregates, traces request path; correlate IDs/time.
- **Deep dive / follow-up:** Cardinality cost retention.
- **Rohit honest angle:** CloudWatch logs angle.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>

## 7. Subnet CIDR /24 /16 calculate?

- **Company:** Capgemini · **Round:** Technical · **Module:** networking · **Verified source:** yes
- **60–90s answer:** /24 256 total 251 AWS usable, /16 65536; plan AZ growth no overlap.
- **Deep dive / follow-up:** VPC peering overlap.
- **Rohit honest angle:** SAA.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>
