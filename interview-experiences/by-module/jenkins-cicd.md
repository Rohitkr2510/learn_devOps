# Jenkins Cicd Interview Questions

Questions: 10 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Explain end-to-end CI/CD pipeline you built?

- **Company:** Amazon · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Git webhook, Jenkins template, test/scan, Docker build, ECR push, deploy EKS/AWS, approval, verify, notify.
- **Deep dive / follow-up:** 60 templates, 1000+ microservices, 3-4h to 10m.
- **Rohit honest angle:** Strongest story, lead with it.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 2. Pipeline succeeds but prod not updated?

- **Company:** TechMahindra · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Wrong branch/tag/image digest, cache, deploy target, rollout not complete, CDN cache.
- **Deep dive / follow-up:** Immutable tag SHA, verify version endpoint.
- **Rohit honest angle:** Release troubleshooting.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 3. Same image Dev QA Prod without rebuild?

- **Company:** TechMahindra · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Build once promote digest, env config separate, approval gates, artifact registry.
- **Deep dive / follow-up:** Config drift, secrets per env.
- **Rohit honest angle:** Template design.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 4. Jenkins job fails randomly artifact upload?

- **Company:** JPMorgan · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Network, credentials expiry, registry permission, disk, agent, retry/idempotency, logs timestamps.
- **Deep dive / follow-up:** ECR permission RCA real.
- **Rohit honest angle:** Own RCA story.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>

## 5. Declarative vs scripted pipeline, shared library?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Declarative structured, scripted Groovy flexible; shared library reusable functions versioned.
- **Deep dive / follow-up:** Hundreds functions, template governance.
- **Rohit honest angle:** Core strength.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 6. Secure CI/CD secrets and supply chain?

- **Company:** Amazon · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Credential store, masked, least privilege, SAST/SCA/Checkmarx, image scan/sign, SBOM, branch protection.
- **Deep dive / follow-up:** OIDC short-lived cloud creds.
- **Rohit honest angle:** Checkmarx automation.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 7. Optimize slow pipeline 40 min?

- **Company:** JPMorgan · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Profile stages, parallel, cache deps/images, smaller tests, agents, incremental, fail fast.
- **Deep dive / follow-up:** Measure, not remove quality gates.
- **Rohit honest angle:** Deployment time metrics.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>

## 8. Rollback strategy production?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Keep previous digest/version, automated health gate, rollback sync, DB migration compatibility.
- **Deep dive / follow-up:** Blue-green/canary, feature flag.
- **Rohit honest angle:** Honest rollback sync wording.
- **Source:** <https://www.geeksforgeeks.org/devops/devops-interview-questions/>

## 9. Blue-green vs canary vs rolling?

- **Company:** Google SRE · **Round:** Design · **Module:** jenkins-cicd · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Blue-green switch, canary gradual %, rolling replace; cost/risk/rollback compare.
- **Deep dive / follow-up:** Automated canary analysis metrics.
- **Rohit honest angle:** Release rhythm 2-3/day.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>

## 10. Tests fail in pipeline what happens?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Fail fast stop promotion, report, developer fixes, no deploy; flaky test quarantine process.
- **Deep dive / follow-up:** Quality gates Sonar coverage.
- **Rohit honest angle:** Real interview pattern.
- **Source:** <https://www.geeksforgeeks.org/devops/devops-interview-questions/>

## 11. CI/CD pipeline with Zero Trust at every stage?

- **Company:** Zscaler · **Round:** Technical panel (reported pattern) · **Module:** jenkins-cicd · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Verify identity and artefact at each step, trust nothing by network position: protected branches and reviewed shared libraries, short-lived OIDC credentials instead of stored keys, least-privilege deploy roles per environment, SAST/SCA and image scanning gates, signed immutable image digest promoted unchanged, approval for production, audit log of who deployed what.
- **Deep dive / follow-up:** Admission checks verifying signatures, secret rotation, break-glass access with expiry.
- **Rohit honest angle:** Jenkins templates, Checkmarx-style gates and ECR flow are real; image signing/OIDC are design knowledge, label them as such.
- **Source:** <https://knok.work/blog/zscaler-devops-engineer-interview.html>

## 12. How do you get productive fast on an unfamiliar proprietary pipeline?

- **Company:** Cisco · **Round:** Technical (reported pattern) · **Module:** jenkins-cicd · **Verified source:** no — unverified/aggregated
- **60–90s answer:** I first map the pipeline to stages I already know: source trigger, build, test, scan, artefact, deploy, verify and notify. Then I read one successful and one failed run end to end, note where credentials, agents and approvals live, and make a small safe change through the normal review path. I document the differences from Jenkins instead of forcing Jenkins habits onto it, and ask who owns the shared templates. That is how I would learn any internal tool: understand the contract, prove one small change, then automate.
- **Deep dive / follow-up:** Shared-library ownership, versioning of pipeline code, escape hatches when the platform team is the bottleneck.
- **Rohit honest angle:** Real base: 60 Jenkins templates and hundreds of shared-library functions at TCS; proprietary-tool adaptation is the transferable part, do not invent Cisco tooling experience.
- **Source:** <https://knok.work/blog/cisco-devops-engineer-interview.html>
