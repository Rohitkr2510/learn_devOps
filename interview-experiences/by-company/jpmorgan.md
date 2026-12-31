# JPMorgan DevOps Interview Experience

Questions: 8 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Connection refused vs timed out?

- **Company:** JPMorgan · **Round:** Technical · **Module:** linux · **Verified source:** yes
- **60–90s answer:** Refused = host reached, no listener/firewall reject. Timeout = packets dropped, SG/route/firewall.
- **Deep dive / follow-up:** ss -ltnp, curl localhost, dig, nc, traceroute layer by layer.
- **Rohit honest angle:** Strong networking basics to learn deeper.
- **Source:** <https://codementee.io/blog/linux-troubleshooting-interview-questions>

## 2. Image cleanup / disk full on agent?

- **Company:** JPMorgan · **Round:** Technical · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Prune dangling, retention by age/tag, separate workspace, alert disk.
- **Deep dive / follow-up:** Never prune in-use, registry lifecycle ECR.
- **Rohit honest angle:** Jenkins agent hygiene.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>

## 3. Jenkins job fails randomly artifact upload?

- **Company:** JPMorgan · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Network, credentials expiry, registry permission, disk, agent, retry/idempotency, logs timestamps.
- **Deep dive / follow-up:** ECR permission RCA real.
- **Rohit honest angle:** Own RCA story.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>

## 4. Optimize slow pipeline 40 min?

- **Company:** JPMorgan · **Round:** Technical · **Module:** jenkins-cicd · **Verified source:** yes
- **60–90s answer:** Profile stages, parallel, cache deps/images, smaller tests, agents, incremental, fail fast.
- **Deep dive / follow-up:** Measure, not remove quality gates.
- **Rohit honest angle:** Deployment time metrics.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>

## 5. Grafana dashboard for microservice?

- **Company:** JPMorgan · **Round:** Technical · **Module:** observability · **Verified source:** yes
- **60–90s answer:** Request rate errors duration saturation, deploy markers, logs link, SLO burn.
- **Deep dive / follow-up:** Avoid vanity panels.
- **Rohit honest angle:** Design honest.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>

## 6. HTTP status 502 503 504 debug?

- **Company:** JPMorgan · **Round:** Scenario · **Module:** networking · **Verified source:** yes
- **60–90s answer:** 502 bad upstream, 503 unavailable/no healthy, 504 gateway timeout; check LB target app logs.
- **Deep dive / follow-up:** Canary half 502 version/config.
- **Rohit honest angle:** Release incident.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>

## 7. Design CI/CD for 1000 microservices?

- **Company:** JPMorgan · **Round:** Design · **Module:** system-design-sre · **Verified source:** yes
- **60–90s answer:** Templates shared library, agents autoscale, artifact registry, env promotion, policy gates, metrics.
- **Deep dive / follow-up:** 60 templates real scale.
- **Rohit honest angle:** Lead story.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>

## 8. Design logging 100+ services 3 regions?

- **Company:** JPMorgan · **Round:** Design · **Module:** system-design-sre · **Verified source:** yes
- **60–90s answer:** Agent collect, buffer Kafka/Kinesis, central store index retention tier, trace ID, access control.
- **Deep dive / follow-up:** Cost cardinality PII.
- **Rohit honest angle:** Design only.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>
