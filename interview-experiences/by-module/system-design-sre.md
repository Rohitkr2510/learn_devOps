# System Design Sre Interview Questions

Questions: 10 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Design CI/CD for 1000 microservices?

- **Company:** JPMorgan · **Round:** Design · **Module:** system-design-sre · **Verified source:** yes
- **60–90s answer:** Templates shared library, agents autoscale, artifact registry, env promotion, policy gates, metrics.
- **Deep dive / follow-up:** 60 templates real scale.
- **Rohit honest angle:** Lead story.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>

## 2. Design logging 100+ services 3 regions?

- **Company:** JPMorgan · **Round:** Design · **Module:** system-design-sre · **Verified source:** yes
- **60–90s answer:** Agent collect, buffer Kafka/Kinesis, central store index retention tier, trace ID, access control.
- **Deep dive / follow-up:** Cost cardinality PII.
- **Rohit honest angle:** Design only.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>

## 3. Flash sale / Big Billion spike design?

- **Company:** Flipkart · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Forecast, load test, pre-scale, cache CDN queue backpressure, degrade non-core, war room.
- **Deep dive / follow-up:** Capacity headroom cost.
- **Rohit honest angle:** Stretch senior.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_zomato-devops-sre-activity-7535200159748726784-PC6D>

## 4. Payment gateway resilient design?

- **Company:** PhonePe · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Idempotency, outbox saga, retry DLQ, reconciliation, strong consistency ledger.
- **Deep dive / follow-up:** Exactly once illusion.
- **Rohit honest angle:** Banking caution.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_devops-devopsengineer-sre-activity-7534131862689005568-gtbs>

## 5. Multi-region active-active vs DR?

- **Company:** Swiggy · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Data replication conflict, traffic routing, RTO RPO, cost complexity; active-passive simpler.
- **Deep dive / follow-up:** DR 10 repos 30m both regions pipeline.
- **Rohit honest angle:** Real DR angle.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_devops-devopsengineer-sre-activity-7534131862689005568-gtbs>

## 6. CAP theorem consistency models?

- **Company:** PhonePe · **Round:** Technical · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Partition choose availability or consistency, eventual vs strong by use case.
- **Deep dive / follow-up:** PACELC latency.
- **Rohit honest angle:** Theory.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_devops-devopsengineer-sre-activity-7534131862689005568-gtbs>

## 7. Cache write-through vs write-back, stampede?

- **Company:** Flipkart · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Through sync DB, back async risk loss; TTL jitter lock stale-while-revalidate.
- **Deep dive / follow-up:** Hot key shard.
- **Rohit honest angle:** Gap.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_zomato-devops-sre-activity-7535200159748726784-PC6D>

## 8. Backpressure and queue design?

- **Company:** Flipkart · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Bounded queue, shed load, autoscale consumers, DLQ, priority, lag alert.
- **Deep dive / follow-up:** At-least-once idempotent consumer.
- **Rohit honest angle:** Kinesis deploy context.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_zomato-devops-sre-activity-7535200159748726784-PC6D>

## 9. 99.99 availability design?

- **Company:** Google SRE · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Multi-AZ, redundancy, SLO error budget, automated failover, chaos, capacity, incident process.
- **Deep dive / follow-up:** Cost diminishing returns.
- **Rohit honest angle:** No fake uptime claim.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>

## 10. Config distribution thousands machines?

- **Company:** Google SRE · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Versioned config, pull/push, staged rollout, validation, rollback, audit.
- **Deep dive / follow-up:** Feature flags.
- **Rohit honest angle:** Template governance parallel.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>

## 11. How do you keep DevOps consistent across cloud and on-premises?

- **Company:** Cisco · **Round:** Technical (reported pattern) · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** I keep one delivery contract and let the target differ underneath: the same versioned artefact, the same quality and security gates, and environment differences only in declared configuration. Infrastructure is described as code where possible, secrets come from a vault rather than files, and every deploy emits the same version, health and audit signals so support looks identical. Where on-premises cannot match cloud, for example scaling or managed services, I name the gap explicitly and design a fallback instead of pretending both are the same.
- **Deep dive / follow-up:** Network reachability, artefact mirroring for restricted sites, drift checks, and who patches the underlying hosts.
- **Rohit honest angle:** His pipelines deploy across AWS services and to EKS; true on-premises fleet operations are not his production claim, so frame this as design plus release discipline.
- **Source:** <https://knok.work/blog/cisco-devops-engineer-interview.html>

## 12. What does chaos engineering prove, and how do you run it safely?

- **Company:** Netflix · **Round:** Reliability (reported pattern) · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** It proves whether the resilience we designed actually works, rather than assuming backups, retries and failover behave under stress. I start with a hypothesis and a steady-state measure such as success rate or latency, inject one controlled failure in a limited blast radius, watch the user-facing signals, and stop automatically if guardrails break. The output is a fix list with owners, not a dramatic outage. I would begin in staging or with a tiny production slice, never by randomly breaking production.
- **Deep dive / follow-up:** Game days, dependency failure versus instance failure, error-budget gating, and proving rollback before the experiment.
- **Rohit honest angle:** DR exercises to both regions and incident releases are adjacent real experience; formal chaos tooling is not a production claim for him.
- **Source:** <https://medium.com/@arvindverma021/netflix-sre-interview-questions-and-answers-18-production-scenarios-every-reliability-engineer-62c354db3819>

## 13. Where does the bulkhead pattern help in microservices?

- **Company:** Netflix · **Round:** Reliability (reported pattern) · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** It isolates resources so one slow dependency cannot consume everything. If a single downstream starts timing out, separate connection pools, concurrency limits and queues per dependency mean that path saturates on its own while unrelated traffic keeps flowing. I pair it with short timeouts, limited retries with backoff, and a circuit breaker, because isolation alone still lets a queue grow forever. The trade-off is more pools to size and monitor, so I would apply it first on critical and historically flaky paths.
- **Deep dive / follow-up:** Thread-pool versus semaphore isolation, queue sizing, load shedding, and measuring saturation per dependency.
- **Rohit honest angle:** Design knowledge grounded in his microservices release work; he has not owned bulkhead tuning in production, so present it as reasoning, not a war story.
- **Source:** <https://medium.com/@arvindverma021/netflix-sre-interview-questions-and-answers-18-production-scenarios-every-reliability-engineer-62c354db3819>
