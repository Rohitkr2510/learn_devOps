# Flipkart DevOps Interview Experience

Questions: 5 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Distributed tracing across services?

- **Company:** Flipkart · **Round:** Technical · **Module:** observability · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Trace ID propagation, spans, sampling tail, latency bottleneck, logs correlation.
- **Deep dive / follow-up:** OpenTelemetry vendor neutral.
- **Rohit honest angle:** Gap learn.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_zomato-devops-sre-activity-7535200159748726784-PC6D>

## 2. L4 vs L7 load balancer?

- **Company:** Flipkart · **Round:** Design · **Module:** networking · **Verified source:** no — unverified/aggregated
- **60–90s answer:** L4 IP/port fast, L7 HTTP routing headers TLS WAF.
- **Deep dive / follow-up:** ALB vs NLB AWS.
- **Rohit honest angle:** Architecture.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_zomato-devops-sre-activity-7535200159748726784-PC6D>

## 3. Flash sale / Big Billion spike design?

- **Company:** Flipkart · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Forecast, load test, pre-scale, cache CDN queue backpressure, degrade non-core, war room.
- **Deep dive / follow-up:** Capacity headroom cost.
- **Rohit honest angle:** Stretch senior.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_zomato-devops-sre-activity-7535200159748726784-PC6D>

## 4. Cache write-through vs write-back, stampede?

- **Company:** Flipkart · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Through sync DB, back async risk loss; TTL jitter lock stale-while-revalidate.
- **Deep dive / follow-up:** Hot key shard.
- **Rohit honest angle:** Gap.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_zomato-devops-sre-activity-7535200159748726784-PC6D>

## 5. Backpressure and queue design?

- **Company:** Flipkart · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Bounded queue, shed load, autoscale consumers, DLQ, priority, lag alert.
- **Deep dive / follow-up:** At-least-once idempotent consumer.
- **Rohit honest angle:** Kinesis deploy context.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_zomato-devops-sre-activity-7535200159748726784-PC6D>
