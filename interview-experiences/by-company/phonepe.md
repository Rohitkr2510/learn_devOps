# PhonePe DevOps Interview Experience

Questions: 4 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Alert design avoid fatigue?

- **Company:** PhonePe · **Round:** SRE · **Module:** observability · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Alert on user impact burn, severity routing, runbook, dedupe, actionable only.
- **Deep dive / follow-up:** Page vs ticket.
- **Rohit honest angle:** Incident releases 50+.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_devops-devopsengineer-sre-activity-7534131862689005568-gtbs>

## 2. Rate limiter design/code?

- **Company:** PhonePe · **Round:** Design · **Module:** python-scripting · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Token bucket per user/IP Redis atomic, burst, headers 429.
- **Deep dive / follow-up:** Distributed fairness.
- **Rohit honest angle:** Gap system design.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_devops-devopsengineer-sre-activity-7534131862689005568-gtbs>

## 3. Payment gateway resilient design?

- **Company:** PhonePe · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Idempotency, outbox saga, retry DLQ, reconciliation, strong consistency ledger.
- **Deep dive / follow-up:** Exactly once illusion.
- **Rohit honest angle:** Banking caution.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_devops-devopsengineer-sre-activity-7534131862689005568-gtbs>

## 4. CAP theorem consistency models?

- **Company:** PhonePe · **Round:** Technical · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Partition choose availability or consistency, eventual vs strong by use case.
- **Deep dive / follow-up:** PACELC latency.
- **Rohit honest angle:** Theory.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_devops-devopsengineer-sre-activity-7534131862689005568-gtbs>
