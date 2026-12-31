# Daily Update Plan

Goal: add 5–10 fresh, deduped DevOps interview questions daily without repeating or copying.

## Workflow (cron, approval-gated)

1. Search public web: company interview experiences (Medium/dev.to/GeeksforGeeks/Reddit/Glassdoor snippets/LinkedIn public posts), rotate companies: Amazon, Google, Microsoft, Oracle, Cisco, Ford, JPMorgan, Zscaler, PhonePe, Flipkart, Swiggy, Capgemini, TechMahindra, Accenture, startups.
2. Open source, record company, round, date, URL. Flag aggregated/social as unverified.
3. Paraphrase question (no verbatim copying), write original 60–90s answer + deep dive + Rohit honest angle (2y5m, Jenkins/AWS/Terraform/Docker, EKS deploy not cluster ops).
4. Dedupe by normalized question text against by-module files; skip duplicates, note pattern frequency instead.
5. Append to by-module/<module>.md and by-company/<company>.md, update README counts.
6. Validate markdown links/counts, commit locally on feat/interview-experiences, open/update PR only after Rohit approval. No auto-push/auto-merge without his explicit approval.
7. Report to Rohit: new questions, companies, gaps to learn that day (one module focus).

## Quality rules

- Real source or clearly labelled generic/unverified. Never invent company/round.
- Honest profile only; Kubernetes/Prometheus/Grafana as learning, not production.
- One topic/day study: read 5 Q, speak answers aloud, do one lab.
