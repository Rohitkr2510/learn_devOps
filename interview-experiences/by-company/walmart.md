# Walmart DevOps Interview Experience

Questions: 3 · Accessed: 2027-01-01 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. App on EC2 in account B must read S3 in account A — how?

- **Company:** Walmart · **Round:** Technical round 1 (candidate post) · **Module:** aws · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Both sides must allow it. The EC2 instance gets an IAM role with s3:GetObject on that bucket/prefix, and the bucket policy in account A allows that role principal. If objects are KMS-encrypted, the key policy must also allow the role. No access keys on the instance, scope to prefix, and test with a denied action to prove least privilege.
- **Deep dive / follow-up:** Bucket owner enforced/ACLs off, VPC endpoint policies, presigned URLs for temporary external access.
- **Rohit honest angle:** IAM roles and ECR permission RCA are real experience.
- **Source:** <https://www.linkedin.com/posts/praveen-singampalli_my-walmart-interview-experience-for-senior-activity-7370647281919987712-xYgl>

## 2. Private-subnet EC2 needs packages, no NAT and no bastion — options?

- **Company:** Walmart · **Round:** Technical round 2 (candidate post) · **Module:** aws · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Keep it private and bring the service to it: VPC interface/gateway endpoints for S3 and other AWS services, a private artefact repository or golden AMI with packages baked in, or Systems Manager for patching and access without inbound ports. If general internet is truly needed, that is what NAT or a proxy is for — I would not open the instance publicly just to patch it.
- **Deep dive / follow-up:** Endpoint policies, PrivateLink, AMI pipeline with Jenkins.
- **Rohit honest angle:** AMI/pipeline thinking fits his Jenkins strength; SSM depth is learning.
- **Source:** <https://www.linkedin.com/posts/praveen-singampalli_my-walmart-interview-experience-for-senior-activity-7370647281919987712-xYgl>

## 3. Reuse an existing VPC in Terraform without hardcoding IDs?

- **Company:** Walmart · **Round:** Technical round 3 (candidate post) · **Module:** terraform · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Look it up with a data source filtered by tag or name, pass its ID into the module, and read subnets with a data source filtered by VPC and tier tag. Variables carry environment differences, remote state stays locked, and plan output is reviewed so a wrong lookup shows before apply. Import is for bringing a resource under management, not for referencing one another team owns.
- **Deep dive / follow-up:** Data source vs remote state outputs, tag governance, for_each over subnet maps.
- **Rohit honest angle:** Terraform plan dry-runs and multi-environment work are real; give his 2 hours to 5 minutes example only if asked for impact.
- **Source:** <https://www.linkedin.com/posts/praveen-singampalli_my-walmart-interview-experience-for-senior-activity-7370647281919987712-xYgl>
