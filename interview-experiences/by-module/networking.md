# Networking Interview Questions

Questions: 8 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. DNS resolution and TTL, record types?

- **Company:** Amazon · **Round:** Technical · **Module:** networking · **Verified source:** yes
- **60–90s answer:** Resolver root TLD authoritative cache TTL; A AAAA CNAME MX TXT ALIAS.
- **Deep dive / follow-up:** Split horizon, propagation myth.
- **Rohit honest angle:** Route53.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 2. TCP vs UDP, handshake?

- **Company:** Microsoft SRE · **Round:** Technical · **Module:** networking · **Verified source:** no — unverified/aggregated
- **60–90s answer:** TCP reliable ordered SYN SYNACK ACK, UDP low latency no guarantee.
- **Deep dive / follow-up:** TLS on top, QUIC UDP.
- **Rohit honest angle:** Basics.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>

## 3. L4 vs L7 load balancer?

- **Company:** Flipkart · **Round:** Design · **Module:** networking · **Verified source:** no — unverified/aggregated
- **60–90s answer:** L4 IP/port fast, L7 HTTP routing headers TLS WAF.
- **Deep dive / follow-up:** ALB vs NLB AWS.
- **Rohit honest angle:** Architecture.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_zomato-devops-sre-activity-7535200159748726784-PC6D>

## 4. Reverse proxy vs load balancer vs CDN?

- **Company:** Swiggy · **Round:** Technical · **Module:** networking · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Proxy forwards client, LB distributes backend, CDN edge cache static/dynamic.
- **Deep dive / follow-up:** Nginx, CloudFront.
- **Rohit honest angle:** Docker demo Nginx.
- **Source:** <https://www.linkedin.com/posts/sowjanya-srinivasan-41275b38_devops-devopsengineer-sre-activity-7534131862689005568-gtbs>

## 5. HTTP status 502 503 504 debug?

- **Company:** JPMorgan · **Round:** Scenario · **Module:** networking · **Verified source:** yes
- **60–90s answer:** 502 bad upstream, 503 unavailable/no healthy, 504 gateway timeout; check LB target app logs.
- **Deep dive / follow-up:** Canary half 502 version/config.
- **Rohit honest angle:** Release incident.
- **Source:** <https://medium.com/@arvindverma021/j-p-morgan-senior-devops-engineer-interview-experience-19-scenario-based-questions-for-a-22-lpa-90cc8ebc241b>

## 6. TLS handshake certificate expiry?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** networking · **Verified source:** yes
- **60–90s answer:** Client hello cert verify key exchange, SNI, chain, expiry monitor ACM auto-renew.
- **Deep dive / follow-up:** mTLS service identity.
- **Rohit honest angle:** ACM theory.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 7. Subnet CIDR /24 /16 calculate?

- **Company:** Capgemini · **Round:** Technical · **Module:** networking · **Verified source:** yes
- **60–90s answer:** /24 256 total 251 AWS usable, /16 65536; plan AZ growth no overlap.
- **Deep dive / follow-up:** VPC peering overlap.
- **Rohit honest angle:** SAA.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>

## 8. Service cannot connect DB troubleshoot?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** networking · **Verified source:** yes
- **60–90s answer:** DNS, route, SG, port listen, credentials, pool limits, logs exact error.
- **Deep dive / follow-up:** nc dig ss, RDS SG source.
- **Rohit honest angle:** Layer method.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 9. Network segmentation for a hybrid-cloud estate?

- **Company:** Zscaler · **Round:** Technical panel (reported pattern) · **Module:** networking · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Segment by trust and function, not one flat network: separate accounts/VPCs per environment, public/private/data subnets, security groups referencing groups not broad CIDRs, private endpoints for AWS services, controlled egress through NAT/firewall, VPN/Direct Connect with route and DNS control for on-prem, and default-deny between segments with only named flows allowed.
- **Deep dive / follow-up:** Microsegmentation, NetworkPolicy in Kubernetes (learning), flow logs to prove what actually talks.
- **Rohit honest angle:** VPC/subnet/NAT work in AWS is defensible; hybrid network design at enterprise scale is theory, say so.
- **Source:** <https://knok.work/blog/zscaler-devops-engineer-interview.html>
