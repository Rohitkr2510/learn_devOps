# Zscaler DevOps Interview Experience

Questions: 2 · Accessed: 2027-01-01 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. CI/CD pipeline with Zero Trust at every stage?

- **Company:** Zscaler · **Round:** Technical panel (reported pattern) · **Module:** jenkins-cicd · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Verify identity and artefact at each step, trust nothing by network position: protected branches and reviewed shared libraries, short-lived OIDC credentials instead of stored keys, least-privilege deploy roles per environment, SAST/SCA and image scanning gates, signed immutable image digest promoted unchanged, approval for production, audit log of who deployed what.
- **Deep dive / follow-up:** Admission checks verifying signatures, secret rotation, break-glass access with expiry.
- **Rohit honest angle:** Jenkins templates, Checkmarx-style gates and ECR flow are real; image signing/OIDC are design knowledge, label them as such.
- **Source:** <https://knok.work/blog/zscaler-devops-engineer-interview.html>

## 2. Network segmentation for a hybrid-cloud estate?

- **Company:** Zscaler · **Round:** Technical panel (reported pattern) · **Module:** networking · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Segment by trust and function, not one flat network: separate accounts/VPCs per environment, public/private/data subnets, security groups referencing groups not broad CIDRs, private endpoints for AWS services, controlled egress through NAT/firewall, VPN/Direct Connect with route and DNS control for on-prem, and default-deny between segments with only named flows allowed.
- **Deep dive / follow-up:** Microsegmentation, NetworkPolicy in Kubernetes (learning), flow logs to prove what actually talks.
- **Rohit honest angle:** VPC/subnet/NAT work in AWS is defensible; hybrid network design at enterprise scale is theory, say so.
- **Source:** <https://knok.work/blog/zscaler-devops-engineer-interview.html>
