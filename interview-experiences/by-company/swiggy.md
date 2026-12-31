# Swiggy DevOps Interview Experience

Questions: 2 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Reverse proxy vs load balancer vs CDN?

- **Company:** Swiggy · **Round:** Technical · **Module:** networking · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Proxy forwards client, LB distributes backend, CDN edge cache static/dynamic.
- **Deep dive / follow-up:** Nginx, CloudFront.
- **Rohit honest angle:** Docker demo Nginx.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_devops-devopsengineer-sre-activity-7534131862689005568-gtbs>

## 2. Multi-region active-active vs DR?

- **Company:** Swiggy · **Round:** Design · **Module:** system-design-sre · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Data replication conflict, traffic routing, RTO RPO, cost complexity; active-passive simpler.
- **Deep dive / follow-up:** DR 10 repos 30m both regions pipeline.
- **Rohit honest angle:** Real DR angle.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_devops-devopsengineer-sre-activity-7534131862689005568-gtbs>
