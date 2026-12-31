# Generic SRE DevOps Interview Experience

Questions: 2 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Prometheus how works, what breaks?

- **Company:** Generic SRE · **Round:** Technical · **Module:** observability · **Verified source:** yes
- **60–90s answer:** Pull scrape, TSDB, PromQL, Alertmanager; cardinality, retention, HA remote write.
- **Deep dive / follow-up:** Pushgateway batch, recording rules.
- **Rohit honest angle:** No hands-on yet, learning module.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>

## 2. Kafka monitoring?

- **Company:** Generic SRE · **Round:** Technical · **Module:** observability · **Verified source:** yes
- **60–90s answer:** Consumer lag, throughput, ISR under-replicated, broker disk/network, rebalance.
- **Deep dive / follow-up:** Producer ack, DLQ.
- **Rohit honest angle:** Kinesis deploy only honest.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>
