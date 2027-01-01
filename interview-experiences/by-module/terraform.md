# Terraform Interview Questions

Questions: 10 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Terraform state, remote backend locking?

- **Company:** TechMahindra · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** State maps resources, S3 backend version/encrypt, DynamoDB lock, least privilege.
- **Deep dive / follow-up:** State sensitive, never edit manually.
- **Rohit honest angle:** Plan dry-run experience.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 2. Plan shows prod RDS destroy recreate, do what?

- **Company:** TechMahindra · **Round:** Scenario · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** Stop, read diff, lifecycle prevent_destroy, moved/import, change causing ForceNew, backup, approval.
- **Deep dive / follow-up:** Never apply blind.
- **Rohit honest angle:** Safety mindset.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 3. Drift detection and correction?

- **Company:** Amazon · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** Scheduled plan, alert diff, decide code vs console change, import/update code, policy prevent console.
- **Deep dive / follow-up:** Driftctl, AWS Config.
- **Rohit honest angle:** CI plan dry-runs.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 4. Modules multi-env Dev QA Prod?

- **Company:** TechMahindra · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** Reusable module, env tfvars/backend separate state/accounts, version pin.
- **Deep dive / follow-up:** Workspace caution prod.
- **Rohit honest angle:** Template reuse parallel.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 5. Apply fails halfway recovery?

- **Company:** TechMahindra · **Round:** Scenario · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** State records created, fix error, plan again idempotent, import orphan, taint/replace carefully.
- **Deep dive / follow-up:** Lock stale force-unlock risk.
- **Rohit honest angle:** 2h to 5m automation.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 6. Resource already exists import?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** terraform import / import block, write config matching, plan no destroy.
- **Deep dive / follow-up:** Data source alternative.
- **Rohit honest angle:** Practise local.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 7. Provider versioning lock file?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** required_providers pin, .terraform.lock.hcl commit, upgrade test plan.
- **Deep dive / follow-up:** Breaking changes changelog.
- **Rohit honest angle:** Governance.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 8. count vs for_each?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** count index fragile removal, for_each map stable key.
- **Deep dive / follow-up:** moved blocks refactor.
- **Rohit honest angle:** Code quality.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 9. Sensitive variables outputs?

- **Company:** Amazon · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** sensitive flag masks CLI not state, use Secrets Manager, restrict state access.
- **Deep dive / follow-up:** Vault, rotation.
- **Rohit honest angle:** Security angle.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 10. Terraform vs CloudFormation vs Ansible?

- **Company:** Capgemini · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** TF multi-cloud declarative infra, CFN AWS native, Ansible config procedural idempotent modules.
- **Deep dive / follow-up:** Immutable infra Packer.
- **Rohit honest angle:** AWS context.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>

## 11. Reuse an existing VPC in Terraform without hardcoding IDs?

- **Company:** Walmart · **Round:** Technical round 3 (candidate post) · **Module:** terraform · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Look it up with a data source filtered by tag or name, pass its ID into the module, and read subnets with a data source filtered by VPC and tier tag. Variables carry environment differences, remote state stays locked, and plan output is reviewed so a wrong lookup shows before apply. Import is for bringing a resource under management, not for referencing one another team owns.
- **Deep dive / follow-up:** Data source vs remote state outputs, tag governance, for_each over subnet maps.
- **Rohit honest angle:** Terraform plan dry-runs and multi-environment work are real; give his 2 hours to 5 minutes example only if asked for impact.
- **Source:** <https://www.linkedin.com/posts/praveen-singampalli_my-walmart-interview-experience-for-senior-activity-7370647281919987712-xYgl>
