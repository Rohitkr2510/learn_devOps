# Docker Interview Questions

Questions: 10 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Image vs container, layers?

- **Company:** TechMahindra · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Image immutable template layers, container running instance writable layer.
- **Deep dive / follow-up:** Cache, copy-on-write, registry digest.
- **Rohit honest angle:** Daily Docker builds in Jenkins.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 2. RUN vs CMD vs ENTRYPOINT?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** RUN build time, CMD default args, ENTRYPOINT main executable.
- **Deep dive / follow-up:** Exec vs shell form, signal handling.
- **Rohit honest angle:** Defend Dockerfile choices.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 3. How do containers talk to each other?

- **Company:** Capgemini · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Same Docker network DNS by container/service name, ports internal; published port only for host.
- **Deep dive / follow-up:** Bridge, host, none, overlay; Compose service discovery maps to K8s Service.
- **Rohit honest angle:** Key prerequisite before K8s, demo locally.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>

## 4. Write a good Dockerfile?

- **Company:** Amazon · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Multi-stage, slim base, non-root, .dockerignore, cache deps first, pin versions, healthcheck.
- **Deep dive / follow-up:** Scan image, no secrets, small attack surface.
- **Rohit honest angle:** Node20/22 incident story.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 5. Container exits immediately, debug?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** docker logs, inspect exit code, run entrypoint manually, check CMD/env/volume.
- **Deep dive / follow-up:** OOM 137, permission, missing file.
- **Rohit honest angle:** Pipeline debugging.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 6. Docker volume vs bind mount?

- **Company:** Datazip · **Round:** Assignment · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Volume managed by Docker, bind host path; tmpfs memory.
- **Deep dive / follow-up:** Backup, permissions, stateful data.
- **Rohit honest angle:** Postgres capstone.
- **Source:** <https://www.geeksforgeeks.org/interview-experiences/datazip-inc-interview-experience-on-campus/>

## 7. How to reduce image size?

- **Company:** TechMahindra · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Multi-stage, alpine/distroless, fewer layers, clean cache same layer.
- **Deep dive / follow-up:** Measure, security tradeoffs musl.
- **Rohit honest angle:** Deployment speed 10 min story.
- **Source:** <https://www.linkedin.com/posts/abhishek-singh-abhi-02208a153_techmahindra-aws-azure-activity-7529465738873528320-lc_U>

## 8. Docker Compose use case and limits?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Local multi-container, service DNS, env, volumes; not prod orchestration HA/scaling.
- **Deep dive / follow-up:** Swarm/K8s difference.
- **Rohit honest angle:** Local labs only honest.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 9. Image cleanup / disk full on agent?

- **Company:** JPMorgan · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Prune dangling, retention by age/tag, separate workspace, alert disk.
- **Deep dive / follow-up:** Never prune in-use, registry lifecycle ECR.
- **Rohit honest angle:** Jenkins agent hygiene.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>

## 10. VM vs container?

- **Company:** Amazon · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** VM hypervisor full OS, container shares kernel namespaces/cgroups, faster lighter.
- **Deep dive / follow-up:** Isolation/security tradeoff.
- **Rohit honest angle:** AWS ECS/EKS context.
- **Source:** <https://www.glassdoor.com/Interview/Amazon-Devops-Engineer-Interview-Questions-EI_IE6036.0,6_KO7,22.htm>

## 11. How do you stop a vulnerable container image reaching production?

- **Company:** Cisco · **Round:** Technical (reported pattern) · **Module:** docker · **Verified source:** no — unverified/aggregated
- **60–90s answer:** The gate sits before promotion, not after deployment. Images are built from pinned, minimal base images, scanned in the pipeline for known vulnerabilities and secrets, and the scan result is tied to the immutable digest. Critical findings fail the build or need a recorded, time-bound exception with an owner. Only the approved digest is promoted between environments, the registry restricts who can push, and rescanning continues after release because a clean image today can gain a disclosed vulnerability tomorrow.
- **Deep dive / follow-up:** SBOM, image signing, base-image refresh cadence, and false-positive handling without weakening the gate.
- **Rohit honest angle:** Docker builds, ECR flow and pipeline scanning gates are his real work; signing and SBOM are design knowledge to label as such.
- **Source:** <https://knok.work/blog/cisco-devops-engineer-interview.html>
