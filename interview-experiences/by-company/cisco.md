# Cisco DevOps Interview Experience

Questions: 4 · Accessed: 2027-01-02 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. How do you get productive fast on an unfamiliar proprietary pipeline?

- **Company:** Cisco · **Round:** Technical (reported pattern) · **Module:** jenkins-cicd · **Verified source:** no — unverified/aggregated
- **60–90s answer:** I first map the pipeline to stages I already know: source trigger, build, test, scan, artefact, deploy, verify and notify. Then I read one successful and one failed run end to end, note where credentials, agents and approvals live, and make a small safe change through the normal review path. I document the differences from Jenkins instead of forcing Jenkins habits onto it, and ask who owns the shared templates. That is how I would learn any internal tool: understand the contract, prove one small change, then automate.
- **Deep dive / follow-up:** Shared-library ownership, versioning of pipeline code, escape hatches when the platform team is the bottleneck.
- **Rohit honest angle:** Real base: 60 Jenkins templates and hundreds of shared-library functions at TCS; proprietary-tool adaptation is the transferable part, do not invent Cisco tooling experience.
- **Source:** <https://knok.work/blog/cisco-devops-engineer-interview.html>

## 2. How do you keep DevOps consistent across cloud and on-premises?

- **Company:** Cisco · **Round:** Technical (reported pattern) · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** I keep one delivery contract and let the target differ underneath: the same versioned artefact, the same quality and security gates, and environment differences only in declared configuration. Infrastructure is described as code where possible, secrets come from a vault rather than files, and every deploy emits the same version, health and audit signals so support looks identical. Where on-premises cannot match cloud, for example scaling or managed services, I name the gap explicitly and design a fallback instead of pretending both are the same.
- **Deep dive / follow-up:** Network reachability, artefact mirroring for restricted sites, drift checks, and who patches the underlying hosts.
- **Rohit honest angle:** His pipelines deploy across AWS services and to EKS; true on-premises fleet operations are not his production claim, so frame this as design plus release discipline.
- **Source:** <https://knok.work/blog/cisco-devops-engineer-interview.html>

## 3. How would you observe both applications and a fleet of network devices?

- **Company:** Cisco · **Round:** Technical (reported pattern) · **Module:** observability · **Verified source:** no — unverified/aggregated
- **60–90s answer:** I would use one incident view but two signal families. Applications give request rate, errors, latency and saturation with trace and log correlation. Devices give interface errors, packet loss, CPU, memory and reachability, collected by polling or streaming telemetry with the device and site as labels. Both feed the same alert routing and runbooks, and dashboards join them by service and location so an application error spike can be checked against the network path underneath it. Alerts stay on user impact, not on every noisy device counter.
- **Deep dive / follow-up:** Cardinality control, clock synchronisation, telemetry sampling, and separating a device fault from an application fault.
- **Rohit honest angle:** CloudWatch and release verification are real; Prometheus/Grafana and network-device telemetry are learning, not production, and he should say so.
- **Source:** <https://knok.work/blog/cisco-devops-engineer-interview.html>

## 4. How do you stop a vulnerable container image reaching production?

- **Company:** Cisco · **Round:** Technical (reported pattern) · **Module:** docker · **Verified source:** no — unverified/aggregated
- **60–90s answer:** The gate sits before promotion, not after deployment. Images are built from pinned, minimal base images, scanned in the pipeline for known vulnerabilities and secrets, and the scan result is tied to the immutable digest. Critical findings fail the build or need a recorded, time-bound exception with an owner. Only the approved digest is promoted between environments, the registry restricts who can push, and rescanning continues after release because a clean image today can gain a disclosed vulnerability tomorrow.
- **Deep dive / follow-up:** SBOM, image signing, base-image refresh cadence, and false-positive handling without weakening the gate.
- **Rohit honest angle:** Docker builds, ECR flow and pipeline scanning gates are his real work; signing and SBOM are design knowledge to label as such.
- **Source:** <https://knok.work/blog/cisco-devops-engineer-interview.html>
