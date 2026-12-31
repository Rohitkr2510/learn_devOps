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
