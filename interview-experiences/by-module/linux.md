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

## 11. Linux host swapping heavily — how do you investigate?

- **Company:** Oracle · **Round:** Technical (scenario guide, 4-8 years band) · **Module:** linux · **Verified source:** no — unverified/aggregated
- **60–90s answer:** I would not restart first. I check free -h and swapon for actual swap use, vmstat si/so for active swapping rather than old pages sitting in swap, then top/ps sorted by memory to find the process, and dmesg/journal for OOM kills. Then I correlate with recent deploys or load: is it a leak, a bigger workload, or wrong limits? Fix the cause — limit, scale, or code fix — and watch si/so return to near zero.
- **Deep dive / follow-up:** Available vs free memory, cgroup memory limits for containers, vm.swappiness, major page faults.
- **Rohit honest angle:** Linux troubleshooting from release/agent hosts is real; deep kernel tuning is learning, say so.
- **Source:** <https://medium.com/@arvindverma021/oracle-devops-cloud-engineer-interview-questions-and-answers-17-real-world-scenarios-for-4-8-4a3092ceebb1>

## 12. What actually happens when you run a command in a terminal?

- **Company:** Adobe · **Round:** Technical (Noida SRE, 2021 report) · **Module:** linux · **Verified source:** no — unverified/aggregated
- **60–90s answer:** The shell parses the line, expands variables and globs, checks aliases, functions and builtins, then searches PATH directories in order for an executable. It forks a child, sets up redirections and pipes, execs the program, and the parent waits and reports the exit code. PATH can be set per user in ~/.bashrc or ~/.profile, or for all users in /etc/profile or /etc/environment depending on shell and login type.
- **Deep dive / follow-up:** Exec vs fork, exit codes in pipelines and pipefail, hash caching of command paths.
- **Rohit honest angle:** Daily Linux shell work; explain plainly, this is a fundamentals-depth question.
- **Source:** <https://www.jointaro.com/interviews/companies/adobe/experiences/site-reliability-engineer-noida-august-1-2021-no-offer-positive-e170c548/>
