# Python Scripting Interview Questions

Questions: 8 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Parse log top errors Python?

- **Company:** Google SRE · **Round:** Coding · **Module:** python-scripting · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Stream file Counter regex, malformed skip, heap top k, complexity.
- **Deep dive / follow-up:** Memory large file.
- **Rohit honest angle:** Python strength Celebrare.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>

## 2. Bash set -euo pipefail?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** python-scripting · **Verified source:** yes
- **60–90s answer:** Exit error unset var pipe failure, safer scripts traps cleanup.
- **Deep dive / follow-up:** Quoting arrays shellcheck.
- **Rohit honest angle:** Automation scripts.
- **Source:** <https://codementee.io/blog/linux-troubleshooting-interview-questions>

## 3. Automate AWS cleanup boto3 safely?

- **Company:** Amazon · **Round:** Coding · **Module:** python-scripting · **Verified source:** yes
- **60–90s answer:** Dry-run list tags age, approval, delete, log, idempotent, least IAM.
- **Deep dive / follow-up:** Pagination error handling.
- **Rohit honest angle:** Python+AWS.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 4. Idempotent script design?

- **Company:** Microsoft SRE · **Round:** Technical · **Module:** python-scripting · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Check state before act, unique keys, retry backoff, safe rerun.
- **Deep dive / follow-up:** API POST idempotency key.
- **Rohit honest angle:** Pipeline rerun.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>

## 5. Rate limiter design/code?

- **Company:** PhonePe · **Round:** Design · **Module:** python-scripting · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Token bucket per user/IP Redis atomic, burst, headers 429.
- **Deep dive / follow-up:** Distributed fairness.
- **Rohit honest angle:** Gap system design.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_devops-devopsengineer-sre-activity-7534131862689005568-gtbs>

## 6. FastAPI health endpoint and async?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** python-scripting · **Verified source:** yes
- **60–90s answer:** /health liveness dependency separate readiness, async IO, uvicorn workers.
- **Deep dive / follow-up:** Connection pool, timeout.
- **Rohit honest angle:** FastAPI defendable.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 7. Groovy shared library structure?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** python-scripting · **Verified source:** yes
- **60–90s answer:** vars steps, src classes, resources, version tag, unit test pipeline.
- **Deep dive / follow-up:** Hundreds functions claim.
- **Rohit honest angle:** Strongest niche.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 8. JSON log distinct user count malformed?

- **Company:** Amazon · **Round:** Coding · **Module:** python-scripting · **Verified source:** yes
- **60–90s answer:** Stream parse try, set distinct, memory tradeoff HyperLogLog approx.
- **Deep dive / follow-up:** 10GB file.
- **Rohit honest angle:** Coding round prep.
- **Source:** <https://www.glassdoor.com/Interview/Amazon-Devops-Engineer-Interview-Questions-EI_IE6036.0,6_KO7,22.htm>

## 9. Database backup script — how do you prove the backup works?

- **Company:** Oracle · **Round:** Technical (scenario guide) · **Module:** python-scripting · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Timestamped dump to a .partial file with set -Eeuo pipefail, check exit status, require non-empty, sha256 checksum, rename only on success, log result, copy off-host encrypted, apply retention. The real proof is a periodic restore into a test database, because a file can exist and still be corrupt. Credentials come from a secret store, never hardcoded.
- **Deep dive / follow-up:** pg_dump custom format and pg_restore --list, RPO/RTO, backup failure alerting.
- **Rohit honest angle:** Scripting and automation are strengths; claim restore testing as practice, not a production DBA role.
- **Source:** <https://medium.com/@arvindverma021/oracle-devops-cloud-engineer-interview-questions-and-answers-17-real-world-scenarios-for-4-8-4a3092ceebb1>
