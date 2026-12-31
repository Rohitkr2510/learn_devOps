# Generic DevOps DevOps Interview Experience

Questions: 27 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Disk is full, what do you do?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** linux · **Verified source:** yes
- **60–90s answer:** df -h, du by directory, find large logs, check deleted-but-open files with lsof, clean safely, add rotation/alert.
- **Deep dive / follow-up:** Never blind rm; truncate/rotate, expand volume, retention policy.
- **Rohit honest angle:** Docker image cleanup angle from pipelines.
- **Source:** <https://codementee.io/blog/linux-troubleshooting-interview-questions>

## 2. Service will not start, steps?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** linux · **Verified source:** yes
- **60–90s answer:** systemctl status, journalctl, config test, port conflict, env/permissions.
- **Deep dive / follow-up:** Reload vs restart, unit file, dependencies.
- **Rohit honest angle:** Jenkins agent/service experience.
- **Source:** <https://codementee.io/blog/linux-troubleshooting-interview-questions>

## 3. kill vs kill -9?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** linux · **Verified source:** yes
- **60–90s answer:** SIGTERM graceful cleanup, SIGKILL force, last resort.
- **Deep dive / follow-up:** Signals, zombie, parent reaping.
- **Rohit honest angle:** Container stop grace period link.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 4. RUN vs CMD vs ENTRYPOINT?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** RUN build time, CMD default args, ENTRYPOINT main executable.
- **Deep dive / follow-up:** Exec vs shell form, signal handling.
- **Rohit honest angle:** Defend Dockerfile choices.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 5. Container exits immediately, debug?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** docker logs, inspect exit code, run entrypoint manually, check CMD/env/volume.
- **Deep dive / follow-up:** OOM 137, permission, missing file.
- **Rohit honest angle:** Pipeline debugging.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 6. Docker Compose use case and limits?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Local multi-container, service DNS, env, volumes; not prod orchestration HA/scaling.
- **Deep dive / follow-up:** Swarm/K8s difference.
- **Rohit honest angle:** Local labs only honest.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 7. Deployment vs ReplicaSet vs StatefulSet vs DaemonSet?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** Deployment manages ReplicaSet rolling; StatefulSet stable identity/storage; DaemonSet per node.
- **Deep dive / follow-up:** Headless service, PVC template.
- **Rohit honest angle:** Explain from mastery module.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 8. Pod Pending reasons?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** kubernetes · **Verified source:** yes
- **60–90s answer:** Insufficient CPU/mem, taints, affinity, PVC unbound, image pull secret, quota.
- **Deep dive / follow-up:** describe events scheduler.
- **Rohit honest angle:** Practise broken pods.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 9. RDS Multi-AZ vs read replica?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** aws · **Verified source:** yes
- **60–90s answer:** Multi-AZ synchronous standby failover HA, replica async read scaling/reporting.
- **Deep dive / follow-up:** Backup PITR, failover DNS.
- **Rohit honest angle:** Architecture cost model.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 10. Declarative vs scripted pipeline, shared library?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Declarative structured, scripted Groovy flexible; shared library reusable functions versioned.
- **Deep dive / follow-up:** Hundreds functions, template governance.
- **Rohit honest angle:** Core strength.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 11. Rollback strategy production?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Keep previous digest/version, automated health gate, rollback sync, DB migration compatibility.
- **Deep dive / follow-up:** Blue-green/canary, feature flag.
- **Rohit honest angle:** Honest rollback sync wording.
- **Source:** <https://www.geeksforgeeks.org/devops/devops-interview-questions/>

## 12. Tests fail in pipeline what happens?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Fail fast stop promotion, report, developer fixes, no deploy; flaky test quarantine process.
- **Deep dive / follow-up:** Quality gates Sonar coverage.
- **Rohit honest angle:** Real interview pattern.
- **Source:** <https://www.geeksforgeeks.org/devops/devops-interview-questions/>

## 13. Resource already exists import?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** terraform import / import block, write config matching, plan no destroy.
- **Deep dive / follow-up:** Data source alternative.
- **Rohit honest angle:** Practise local.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 14. Provider versioning lock file?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** required_providers pin, .terraform.lock.hcl commit, upgrade test plan.
- **Deep dive / follow-up:** Breaking changes changelog.
- **Rohit honest angle:** Governance.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 15. count vs for_each?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** terraform · **Verified source:** yes
- **60–90s answer:** count index fragile removal, for_each map stable key.
- **Deep dive / follow-up:** moved blocks refactor.
- **Rohit honest angle:** Code quality.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 16. TLS handshake certificate expiry?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** networking · **Verified source:** yes
- **60–90s answer:** Client hello cert verify key exchange, SNI, chain, expiry monitor ACM auto-renew.
- **Deep dive / follow-up:** mTLS service identity.
- **Rohit honest angle:** ACM theory.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 17. Service cannot connect DB troubleshoot?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** networking · **Verified source:** yes
- **60–90s answer:** DNS, route, SG, port listen, credentials, pool limits, logs exact error.
- **Deep dive / follow-up:** nc dig ss, RDS SG source.
- **Rohit honest angle:** Layer method.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 18. Git branching strategy release?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** git · **Verified source:** yes
- **60–90s answer:** Trunk/main short branches PR checks, release tag, hotfix cherry-pick.
- **Deep dive / follow-up:** GitFlow overhead.
- **Rohit honest angle:** 1000 repos templates.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 19. Undo commit pushed?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** git · **Verified source:** yes
- **60–90s answer:** Revert public, reset private, reflog recovery.
- **Deep dive / follow-up:** Force push danger protected branch.
- **Rohit honest angle:** Safety.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 20. Cherry-pick vs merge?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** git · **Verified source:** yes
- **60–90s answer:** Pick single commit vs integrate branch history.
- **Deep dive / follow-up:** Hotfix to release.
- **Rohit honest angle:** Release work.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 21. GitOps ArgoCD how works?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** git · **Verified source:** yes
- **60–90s answer:** Git desired state, Argo syncs cluster, drift self-heal, PR approval audit.
- **Deep dive / follow-up:** Secrets external, app of apps.
- **Rohit honest angle:** Learning, Jenkins current.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 22. Bash set -euo pipefail?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** python-scripting · **Verified source:** yes
- **60–90s answer:** Exit error unset var pipe failure, safer scripts traps cleanup.
- **Deep dive / follow-up:** Quoting arrays shellcheck.
- **Rohit honest angle:** Automation scripts.
- **Source:** <https://codementee.io/blog/linux-troubleshooting-interview-questions>

## 23. FastAPI health endpoint and async?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** python-scripting · **Verified source:** yes
- **60–90s answer:** /health liveness dependency separate readiness, async IO, uvicorn workers.
- **Deep dive / follow-up:** Connection pool, timeout.
- **Rohit honest angle:** FastAPI defendable.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 24. Groovy shared library structure?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** python-scripting · **Verified source:** yes
- **60–90s answer:** vars steps, src classes, resources, version tag, unit test pipeline.
- **Deep dive / follow-up:** Hundreds functions claim.
- **Rohit honest angle:** Strongest niche.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 25. Knowledge sharing / mentoring?

- **Company:** Generic DevOps · **Round:** Manager · **Module:** hr-behavioral · **Verified source:** yes
- **60–90s answer:** 50+ KT sessions, 4 engineers knowledge transfer, 1000+ deployment reviews joined.
- **Deep dive / follow-up:** Say KT not mentored broadly.
- **Rohit honest angle:** Settled metrics.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 26. Kubernetes experience gap answer?

- **Company:** Generic DevOps · **Round:** Technical HR · **Module:** hr-behavioral · **Verified source:** yes
- **60–90s answer:** Pipelines build Docker deploy EKS via AWS commands, separate team cluster ops; now Kind/Helm hands-on learning track, can explain/troubleshoot basics.
- **Deep dive / follow-up:** Never claim prod K8s.
- **Rohit honest angle:** Honesty differentiator.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 27. Notice period expected CTC location?

- **Company:** Generic DevOps · **Round:** HR · **Module:** hr-behavioral · **Verified source:** yes
- **60–90s answer:** 90 days negotiable, expected 15 LPA, open relocate; current only if asked 9.83 (9 fixed).
- **Deep dive / follow-up:** No buyout/leaves mention.
- **Rohit honest angle:** Standing rule.
- **Source:** <https://sottena.com/interview-questions/devops/>
