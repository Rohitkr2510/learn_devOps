# Observability Interview Questions

Questions: 8 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. SLI SLO SLA error budget?

- **Company:** Google SRE · **Round:** SRE · **Module:** observability · **Verified source:** no — unverified/aggregated
- **60–90s answer:** SLI measure, SLO target, SLA contract, budget allowed failure decides release pace.
- **Deep dive / follow-up:** Burn rate alerts multi-window.
- **Rohit honest angle:** Learn, no fake prod SLO claim.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>

## 2. Four golden signals?

- **Company:** Microsoft SRE · **Round:** SRE · **Module:** observability · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Latency traffic errors saturation.
- **Deep dive / follow-up:** USE/RED methods.
- **Rohit honest angle:** Dashboard design.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>

## 3. Prometheus how works, what breaks?

- **Company:** Generic SRE · **Round:** Technical · **Module:** observability · **Verified source:** yes
- **60–90s answer:** Pull scrape, TSDB, PromQL, Alertmanager; cardinality, retention, HA remote write.
- **Deep dive / follow-up:** Pushgateway batch, recording rules.
- **Rohit honest angle:** No hands-on yet, learning module.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>

## 4. Grafana dashboard for microservice?

- **Company:** JPMorgan · **Round:** Technical · **Module:** observability · **Verified source:** yes
- **60–90s answer:** Request rate errors duration saturation, deploy markers, logs link, SLO burn.
- **Deep dive / follow-up:** Avoid vanity panels.
- **Rohit honest angle:** Design honest.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>

## 5. Alert design avoid fatigue?

- **Company:** PhonePe · **Round:** SRE · **Module:** observability · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Alert on user impact burn, severity routing, runbook, dedupe, actionable only.
- **Deep dive / follow-up:** Page vs ticket.
- **Rohit honest angle:** Incident releases 50+.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_devops-devopsengineer-sre-activity-7534131862689005568-gtbs>

## 6. Distributed tracing across services?

- **Company:** Flipkart · **Round:** Technical · **Module:** observability · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Trace ID propagation, spans, sampling tail, latency bottleneck, logs correlation.
- **Deep dive / follow-up:** OpenTelemetry vendor neutral.
- **Rohit honest angle:** Gap learn.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_zomato-devops-sre-activity-7535200159748726784-PC6D>

## 7. Logs metrics traces difference?

- **Company:** Capgemini · **Round:** Technical · **Module:** observability · **Verified source:** yes
- **60–90s answer:** Logs events, metrics aggregates, traces request path; correlate IDs/time.
- **Deep dive / follow-up:** Cardinality cost retention.
- **Rohit honest angle:** CloudWatch logs angle.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>

## 8. Kafka monitoring?

- **Company:** Generic SRE · **Round:** Technical · **Module:** observability · **Verified source:** yes
- **60–90s answer:** Consumer lag, throughput, ISR under-replicated, broker disk/network, rebalance.
- **Deep dive / follow-up:** Producer ack, DLQ.
- **Rohit honest angle:** Kinesis deploy only honest.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>

## 9. How would you observe both applications and a fleet of network devices?

- **Company:** Cisco · **Round:** Technical (reported pattern) · **Module:** observability · **Verified source:** no — unverified/aggregated
- **60–90s answer:** I would use one incident view but two signal families. Applications give request rate, errors, latency and saturation with trace and log correlation. Devices give interface errors, packet loss, CPU, memory and reachability, collected by polling or streaming telemetry with the device and site as labels. Both feed the same alert routing and runbooks, and dashboards join them by service and location so an application error spike can be checked against the network path underneath it. Alerts stay on user impact, not on every noisy device counter.
- **Deep dive / follow-up:** Cardinality control, clock synchronisation, telemetry sampling, and separating a device fault from an application fault.
- **Rohit honest angle:** CloudWatch and release verification are real; Prometheus/Grafana and network-device telemetry are learning, not production, and he should say so.
- **Source:** <https://knok.work/blog/cisco-devops-engineer-interview.html>
