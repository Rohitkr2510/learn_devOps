# Netflix DevOps Interview Experience

Questions: 3 · Accessed: 2027-01-02 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. What does chaos engineering prove, and how do you run it safely?

- **Company:** Netflix · **Round:** Reliability (reported pattern) · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** It proves whether the resilience we designed actually works, rather than assuming backups, retries and failover behave under stress. I start with a hypothesis and a steady-state measure such as success rate or latency, inject one controlled failure in a limited blast radius, watch the user-facing signals, and stop automatically if guardrails break. The output is a fix list with owners, not a dramatic outage. I would begin in staging or with a tiny production slice, never by randomly breaking production.
- **Deep dive / follow-up:** Game days, dependency failure versus instance failure, error-budget gating, and proving rollback before the experiment.
- **Rohit honest angle:** DR exercises to both regions and incident releases are adjacent real experience; formal chaos tooling is not a production claim for him.
- **Source:** <https://medium.com/@arvindverma021/netflix-sre-interview-questions-and-answers-18-production-scenarios-every-reliability-engineer-62c354db3819>

## 2. Where does the bulkhead pattern help in microservices?

- **Company:** Netflix · **Round:** Reliability (reported pattern) · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** It isolates resources so one slow dependency cannot consume everything. If a single downstream starts timing out, separate connection pools, concurrency limits and queues per dependency mean that path saturates on its own while unrelated traffic keeps flowing. I pair it with short timeouts, limited retries with backoff, and a circuit breaker, because isolation alone still lets a queue grow forever. The trade-off is more pools to size and monitor, so I would apply it first on critical and historically flaky paths.
- **Deep dive / follow-up:** Thread-pool versus semaphore isolation, queue sizing, load shedding, and measuring saturation per dependency.
- **Rohit honest angle:** Design knowledge grounded in his microservices release work; he has not owned bulkhead tuning in production, so present it as reasoning, not a war story.
- **Source:** <https://medium.com/@arvindverma021/netflix-sre-interview-questions-and-answers-18-production-scenarios-every-reliability-engineer-62c354db3819>

## 3. How do you design a service to survive losing one Availability Zone?

- **Company:** Netflix · **Round:** Reliability (reported pattern) · **Module:** aws · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Replicas must already run in more than one zone, with the load balancer sending traffic only to healthy targets and enough spare capacity in the surviving zones to absorb the shift. Data is the harder half: the database needs a Multi-AZ or replicated setup with a tested failover, and anything stored on a single instance disk is treated as disposable. Then I test it by draining a zone in a controlled exercise, because untested failover usually fails on capacity, DNS caching or a forgotten single-zone dependency.
- **Deep dive / follow-up:** Topology spread and anti-affinity, PodDisruptionBudgets, stateful workloads, and cost of idle headroom.
- **Rohit honest angle:** AWS deployment and DR work are real; his pipelines deploy to EKS while cluster operations sit with a separate team, so keep Kubernetes mechanics as learning.
- **Source:** <https://medium.com/@arvindverma021/netflix-sre-interview-questions-and-answers-18-production-scenarios-every-reliability-engineer-62c354db3819>
