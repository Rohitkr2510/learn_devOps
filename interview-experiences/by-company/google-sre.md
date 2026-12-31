# Google SRE DevOps Interview Experience

Questions: 8 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Load average high but CPU low, why?

- **Company:** Google SRE · **Round:** Troubleshooting · **Module:** linux · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Processes waiting on IO/uninterruptible sleep, disk/network bottleneck.
- **Deep dive / follow-up:** top states D, iostat await, NFS, swap.
- **Rohit honest angle:** Gap: practise on VM.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>

## 2. Find top IPs / errors in log file?

- **Company:** Google SRE · **Round:** Coding · **Module:** linux · **Verified source:** no — unverified/aggregated
- **60–90s answer:** awk/grep/sort/uniq -c/sort -nr/head, explain memory.
- **Deep dive / follow-up:** Streaming vs loading, malformed lines.
- **Rohit honest angle:** Python scripting strength.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>

## 3. Liveness vs readiness vs startup probe?

- **Company:** Google SRE · **Round:** Technical · **Module:** kubernetes · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Liveness restart, readiness traffic, startup slow boot protection.
- **Deep dive / follow-up:** Wrong probe causes CrashLoop.
- **Rohit honest angle:** JPM health check scenario.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>

## 4. Blue-green vs canary vs rolling?

- **Company:** Google SRE · **Round:** Design · **Module:** jenkins-cicd · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Blue-green switch, canary gradual %, rolling replace; cost/risk/rollback compare.
- **Deep dive / follow-up:** Automated canary analysis metrics.
- **Rohit honest angle:** Release rhythm 2-3/day.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>

## 5. SLI SLO SLA error budget?

- **Company:** Google SRE · **Round:** SRE · **Module:** observability · **Verified source:** no — unverified/aggregated
- **60–90s answer:** SLI measure, SLO target, SLA contract, budget allowed failure decides release pace.
- **Deep dive / follow-up:** Burn rate alerts multi-window.
- **Rohit honest angle:** Learn, no fake prod SLO claim.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>

## 6. Parse log top errors Python?

- **Company:** Google SRE · **Round:** Coding · **Module:** python-scripting · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Stream file Counter regex, malformed skip, heap top k, complexity.
- **Deep dive / follow-up:** Memory large file.
- **Rohit honest angle:** Python strength Celebrare.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>

## 7. 99.99 availability design?

- **Company:** Google SRE · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Multi-AZ, redundancy, SLO error budget, automated failover, chaos, capacity, incident process.
- **Deep dive / follow-up:** Cost diminishing returns.
- **Rohit honest angle:** No fake uptime claim.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>

## 8. Config distribution thousands machines?

- **Company:** Google SRE · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Versioned config, pull/push, staged rollout, validation, rollback, audit.
- **Deep dive / follow-up:** Feature flags.
- **Rohit honest angle:** Template governance parallel.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>
