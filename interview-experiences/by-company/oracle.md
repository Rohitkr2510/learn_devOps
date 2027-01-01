# Oracle DevOps Interview Experience

Questions: 2 · Accessed: 2027-01-01 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Linux host swapping heavily — how do you investigate?

- **Company:** Oracle · **Round:** Technical (scenario guide, 4-8 years band) · **Module:** linux · **Verified source:** no — unverified/aggregated
- **60–90s answer:** I would not restart first. I check free -h and swapon for actual swap use, vmstat si/so for active swapping rather than old pages sitting in swap, then top/ps sorted by memory to find the process, and dmesg/journal for OOM kills. Then I correlate with recent deploys or load: is it a leak, a bigger workload, or wrong limits? Fix the cause — limit, scale, or code fix — and watch si/so return to near zero.
- **Deep dive / follow-up:** Available vs free memory, cgroup memory limits for containers, vm.swappiness, major page faults.
- **Rohit honest angle:** Linux troubleshooting from release/agent hosts is real; deep kernel tuning is learning, say so.
- **Source:** <https://medium.com/@arvindverma021/oracle-devops-cloud-engineer-interview-questions-and-answers-17-real-world-scenarios-for-4-8-4a3092ceebb1>

## 2. Database backup script — how do you prove the backup works?

- **Company:** Oracle · **Round:** Technical (scenario guide) · **Module:** python-scripting · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Timestamped dump to a .partial file with set -Eeuo pipefail, check exit status, require non-empty, sha256 checksum, rename only on success, log result, copy off-host encrypted, apply retention. The real proof is a periodic restore into a test database, because a file can exist and still be corrupt. Credentials come from a secret store, never hardcoded.
- **Deep dive / follow-up:** pg_dump custom format and pg_restore --list, RPO/RTO, backup failure alerting.
- **Rohit honest angle:** Scripting and automation are strengths; claim restore testing as practice, not a production DBA role.
- **Source:** <https://medium.com/@arvindverma021/oracle-devops-cloud-engineer-interview-questions-and-answers-17-real-world-scenarios-for-4-8-4a3092ceebb1>
