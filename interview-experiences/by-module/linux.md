# Linux Interview Questions

Questions: 10 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Server is slow, how do you investigate?

- **Company:** Capgemini · **Round:** Technical · **Module:** linux · **Verified source:** yes
- **60–90s answer:** Check load vs CPUs, top, memory, disk IO, network, logs, recent change. Find saturated resource first.
- **Deep dive / follow-up:** uptime, top %wa, free, iostat, ss, journalctl; correlate with deploy.
- **Rohit honest angle:** Honest: Linux basics, release troubleshooting at TCS; practise iostat/vmstat.
- **Source:** <https://medium.com/@arvindverma021/capgemini-devops-engineer-interview-experience-29-practical-questions-with-production-based-529d7f0a5749>

## 2. Disk is full, what do you do?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** linux · **Verified source:** yes
- **60–90s answer:** df -h, du by directory, find large logs, check deleted-but-open files with lsof, clean safely, add rotation/alert.
- **Deep dive / follow-up:** Never blind rm; truncate/rotate, expand volume, retention policy.
- **Rohit honest angle:** Docker image cleanup angle from pipelines.
- **Source:** <https://codementee.io/blog/linux-troubleshooting-interview-questions>

## 3. Connection refused vs timed out?

- **Company:** JPMorgan · **Round:** Technical · **Module:** linux · **Verified source:** yes
- **60–90s answer:** Refused = host reached, no listener/firewall reject. Timeout = packets dropped, SG/route/firewall.
- **Deep dive / follow-up:** ss -ltnp, curl localhost, dig, nc, traceroute layer by layer.
- **Rohit honest angle:** Strong networking basics to learn deeper.
- **Source:** <https://codementee.io/blog/linux-troubleshooting-interview-questions>

## 4. Service will not start, steps?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** linux · **Verified source:** yes
- **60–90s answer:** systemctl status, journalctl, config test, port conflict, env/permissions.
- **Deep dive / follow-up:** Reload vs restart, unit file, dependencies.
- **Rohit honest angle:** Jenkins agent/service experience.
- **Source:** <https://codementee.io/blog/linux-troubleshooting-interview-questions>

## 5. chmod 755 and chown meaning?

- **Company:** Datazip · **Round:** Online test · **Module:** linux · **Verified source:** yes
- **60–90s answer:** Owner rwx, group/others rx. chown changes owner/group.
- **Deep dive / follow-up:** umask, ACL, least privilege, never 777 in prod.
- **Rohit honest angle:** Basic, answer confidently.
- **Source:** <https://www.geeksforgeeks.org/interview-experiences/datazip-inc-interview-experience-on-campus/>

## 6. kill vs kill -9?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** linux · **Verified source:** yes
- **60–90s answer:** SIGTERM graceful cleanup, SIGKILL force, last resort.
- **Deep dive / follow-up:** Signals, zombie, parent reaping.
- **Rohit honest angle:** Container stop grace period link.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 7. Load average high but CPU low, why?

- **Company:** Google SRE · **Round:** Troubleshooting · **Module:** linux · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Processes waiting on IO/uninterruptible sleep, disk/network bottleneck.
- **Deep dive / follow-up:** top states D, iostat await, NFS, swap.
- **Rohit honest angle:** Gap: practise on VM.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>

## 8. Find top IPs / errors in log file?

- **Company:** Google SRE · **Round:** Coding · **Module:** linux · **Verified source:** no — unverified/aggregated
- **60–90s answer:** awk/grep/sort/uniq -c/sort -nr/head, explain memory.
- **Deep dive / follow-up:** Streaming vs loading, malformed lines.
- **Rohit honest angle:** Python scripting strength.
- **Source:** <https://platformsignals.dev/articles/the-sre-interview-gauntlet-slis-prometheus-kubernetes-and-system-design/>

## 9. What happens when you type a URL?

- **Company:** Amazon · **Round:** Technical screen · **Module:** linux · **Verified source:** yes
- **60–90s answer:** DNS, TCP, TLS, HTTP, LB/proxy, app, DB, response.
- **Deep dive / follow-up:** CDN, cache, HTTP/2, cert validation.
- **Rohit honest angle:** Explain with AWS ALB/Route53.
- **Source:** <https://portlumeai.com/companies/amazon-devops-engineer>

## 10. Process vs thread, zombie process?

- **Company:** Microsoft SRE · **Round:** Technical · **Module:** linux · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Process isolated memory, threads share; zombie exited but parent not waited.
- **Deep dive / follow-up:** Fork/exec, container PID1 reaping.
- **Rohit honest angle:** Docker PID1 angle.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>
